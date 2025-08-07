import streamlit as st
import json
import os
from datetime import datetime
import re
from survey_config import SURVEY_QUESTIONS
from data_handler import save_response, load_responses, get_response_count
from chart_generator import generate_charts
from styles import apply_custom_styles

# Apply custom styling
apply_custom_styles()

# Initialize session state
if 'page' not in st.session_state:
    st.session_state.page = 'survey'

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def render_survey_page():
    """Render the survey submission page"""
    st.title("📋 설문조사")
    st.markdown("---")
    
    # Display response count
    response_count = get_response_count()
    st.info(f"현재까지 {response_count}명이 참여했습니다.")
    
    with st.form("survey_form"):
        st.subheader("📧 기본 정보")
        
        # Email collection (required)
        email = st.text_input(
            "이메일 주소 *",
            placeholder="example@email.com",
            help="결과 공유 및 후속 연락을 위해 필요합니다."
        )
        
        st.markdown("---")
        st.subheader("📝 설문 항목")
        
        responses = {}
        
        # Render each question based on its type
        for i, question in enumerate(SURVEY_QUESTIONS):
            st.markdown(f"**{i+1}. {question['text']}**")
            
            if question['required']:
                st.markdown("*필수 항목")
            
            if question['type'] == 'single_choice':
                response = st.radio(
                    f"question_{i}",
                    question['options'],
                    index=None,
                    label_visibility="collapsed",
                    key=f"q_{i}"
                )
                responses[f"question_{i}"] = {
                    'question': question['text'],
                    'type': question['type'],
                    'response': response,
                    'required': question['required']
                }
                
            elif question['type'] == 'multiple_choice':
                selected_options = []
                for option in question['options']:
                    if st.checkbox(option, key=f"q_{i}_{option}"):
                        selected_options.append(option)
                
                responses[f"question_{i}"] = {
                    'question': question['text'],
                    'type': question['type'],
                    'response': selected_options,
                    'required': question['required']
                }
                
            elif question['type'] == 'text_input':
                if question.get('multiline', False):
                    response = st.text_area(
                        f"question_{i}",
                        placeholder="여기에 답변을 입력해주세요...",
                        label_visibility="collapsed",
                        key=f"q_{i}"
                    )
                else:
                    response = st.text_input(
                        f"question_{i}",
                        placeholder="답변을 입력해주세요",
                        label_visibility="collapsed",
                        key=f"q_{i}"
                    )
                
                responses[f"question_{i}"] = {
                    'question': question['text'],
                    'type': question['type'],
                    'response': response,
                    'required': question['required']
                }
            
            st.markdown("<br>", unsafe_allow_html=True)
        
        # Submit button
        submitted = st.form_submit_button(
            "📤 설문 제출하기",
            use_container_width=True,
            type="primary"
        )
        
        if submitted:
            # Validation
            errors = []
            
            # Email validation
            if not email:
                errors.append("이메일 주소는 필수 항목입니다.")
            elif not validate_email(email):
                errors.append("올바른 이메일 형식을 입력해주세요.")
            
            # Question validation
            for key, response_data in responses.items():
                if response_data['required']:
                    if response_data['type'] in ['single_choice', 'text_input']:
                        if not response_data['response']:
                            errors.append(f"'{response_data['question']}'은(는) 필수 항목입니다.")
                    elif response_data['type'] == 'multiple_choice':
                        if not response_data['response']:
                            errors.append(f"'{response_data['question']}'에서 최소 1개 이상 선택해주세요.")
            
            if errors:
                for error in errors:
                    st.error(error)
            else:
                # Save response
                response_data = {
                    'email': email,
                    'timestamp': datetime.now().isoformat(),
                    'responses': responses
                }
                
                if save_response(response_data):
                    st.success("✅ 설문이 성공적으로 제출되었습니다!")
                    st.balloons()
                    st.info("결과 페이지에서 집계된 결과를 확인하실 수 있습니다.")
                else:
                    st.error("설문 제출 중 오류가 발생했습니다. 다시 시도해주세요.")

def render_results_page():
    """Render the survey results page"""
    st.title("📊 설문조사 결과")
    st.markdown("---")
    
    responses = load_responses()
    
    if not responses:
        st.warning("아직 제출된 설문이 없습니다.")
        return
    
    # Display total responses
    st.metric("총 응답 수", len(responses))
    st.markdown("---")
    
    # Generate and display charts
    charts = generate_charts(responses)
    
    for i, (question_key, chart_data) in enumerate(charts.items()):
        if chart_data['chart'] is not None:
            st.subheader(f"{i+1}. {chart_data['question']}")
            st.plotly_chart(chart_data['chart'], use_container_width=True)
            
            # Show summary statistics
            if chart_data['stats']:
                with st.expander("상세 통계"):
                    for stat_key, stat_value in chart_data['stats'].items():
                        st.write(f"**{stat_key}**: {stat_value}")
            
            st.markdown("---")

def main():
    """Main application"""
    # Sidebar navigation
    st.sidebar.title("🔍 네비게이션")
    
    # Page selection
    if st.sidebar.button("📋 설문조사", use_container_width=True):
        st.session_state.page = 'survey'
    
    if st.sidebar.button("📊 결과 보기", use_container_width=True):
        st.session_state.page = 'results'
    
    st.sidebar.markdown("---")
    
    # Display current page info
    if st.session_state.page == 'survey':
        st.sidebar.info("현재 페이지: 설문조사")
    else:
        st.sidebar.info("현재 페이지: 결과 보기")
    
    # Response count in sidebar
    response_count = get_response_count()
    st.sidebar.metric("총 참여자 수", response_count)
    
    # Render selected page
    if st.session_state.page == 'survey':
        render_survey_page()
    else:
        render_results_page()

if __name__ == "__main__":
    main()
