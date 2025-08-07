import streamlit as st
import json
import os
from datetime import datetime
import re
from survey_config import get_survey_questions
from question_manager import load_questions, add_question, update_question, delete_question, get_question_types, validate_question_data
from data_handler import save_response, load_responses, get_response_count
from chart_generator import generate_charts
from styles import apply_custom_styles

# Apply custom styling
apply_custom_styles()

# Initialize session state
if 'page' not in st.session_state:
    st.session_state.page = 'survey'
if 'editing_question' not in st.session_state:
    st.session_state.editing_question = None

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
        
        # Get current questions
        current_questions = get_survey_questions()
        
        # Render each question based on its type
        for i, question in enumerate(current_questions):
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

def render_admin_page():
    """Render the admin/question management page"""
    st.title("⚙️ 설문조사 관리")
    st.markdown("---")
    
    # Tabs for different admin functions
    tab1, tab2 = st.tabs(["📝 질문 목록", "➕ 질문 추가"])
    
    with tab1:
        st.subheader("현재 설문 질문")
        
        questions = load_questions()
        
        if not questions:
            st.warning("등록된 질문이 없습니다. '질문 추가' 탭에서 새 질문을 추가하세요.")
            return
        
        # Display questions with edit/delete options
        for i, question in enumerate(questions):
            with st.container():
                col1, col2, col3 = st.columns([6, 1, 1])
                
                with col1:
                    st.markdown(f"**{i+1}. {question['text']}**")
                    st.caption(f"유형: {get_question_type_label(question['type'])} | {'필수' if question.get('required', False) else '선택'}")
                    
                    if question['type'] in ['single_choice', 'multiple_choice']:
                        st.caption(f"선택지: {', '.join(question.get('options', []))}")
                
                with col2:
                    if st.button("✏️", key=f"edit_{i}", help="수정"):
                        st.session_state.editing_question = i
                        st.session_state.page = 'admin'
                        st.rerun()
                
                with col3:
                    if st.button("🗑️", key=f"delete_{i}", help="삭제"):
                        if delete_question(i):
                            st.success(f"질문 {i+1}이 삭제되었습니다.")
                            st.rerun()
                        else:
                            st.error("질문 삭제 중 오류가 발생했습니다.")
                
                st.markdown("---")
        
        # Edit form
        if st.session_state.editing_question is not None:
            edit_index = st.session_state.editing_question
            if 0 <= edit_index < len(questions):
                st.subheader(f"질문 {edit_index + 1} 수정")
                
                question_to_edit = questions[edit_index]
                
                with st.form(f"edit_question_form_{edit_index}"):
                    # Question text
                    question_text = st.text_area(
                        "질문 내용 *",
                        value=question_to_edit['text'],
                        help="질문의 내용을 입력하세요."
                    )
                    
                    # Question type
                    question_types = get_question_types()
                    current_type_index = next(
                        (i for i, qt in enumerate(question_types) if qt['value'] == question_to_edit['type']),
                        0
                    )
                    
                    selected_type = st.selectbox(
                        "질문 유형 *",
                        options=[qt['value'] for qt in question_types],
                        format_func=lambda x: next(qt['label'] for qt in question_types if qt['value'] == x),
                        index=current_type_index
                    )
                    
                    # Options for choice questions
                    options_list = []
                    if selected_type in ['single_choice', 'multiple_choice']:
                        st.subheader("선택지")
                        existing_options = question_to_edit.get('options', [''])
                        
                        for j, option in enumerate(existing_options):
                            option_value = st.text_input(f"선택지 {j+1}", value=option, key=f"edit_option_{edit_index}_{j}")
                            if option_value.strip():
                                options_list.append(option_value.strip())
                        
                        # Add more options
                        num_additional = st.number_input("추가 선택지 개수", min_value=0, max_value=10, value=0, key=f"edit_additional_{edit_index}")
                        for j in range(num_additional):
                            option_value = st.text_input(f"추가 선택지 {j+1}", key=f"edit_new_option_{edit_index}_{j}")
                            if option_value.strip():
                                options_list.append(option_value.strip())
                    
                    # Multiline option for text input
                    multiline = False
                    if selected_type == 'text_input':
                        multiline = st.checkbox("여러 줄 입력 허용", value=question_to_edit.get('multiline', False))
                    
                    # Required option
                    required = st.checkbox("필수 항목", value=question_to_edit.get('required', False))
                    
                    # Form buttons
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        if st.form_submit_button("✅ 수정 완료", type="primary"):
                            # Prepare question data
                            question_data = {
                                'text': question_text,
                                'type': selected_type,
                                'required': required
                            }
                            
                            if selected_type in ['single_choice', 'multiple_choice']:
                                question_data['options'] = options_list
                            elif selected_type == 'text_input':
                                question_data['multiline'] = multiline
                            
                            # Validate
                            errors = validate_question_data(question_data)
                            
                            if errors:
                                for error in errors:
                                    st.error(error)
                            else:
                                if update_question(edit_index, question_data):
                                    st.success("질문이 성공적으로 수정되었습니다!")
                                    st.session_state.editing_question = None
                                    st.rerun()
                                else:
                                    st.error("질문 수정 중 오류가 발생했습니다.")
                    
                    with col2:
                        if st.form_submit_button("❌ 취소"):
                            st.session_state.editing_question = None
                            st.rerun()
    
    with tab2:
        st.subheader("새 질문 추가")
        
        with st.form("add_question_form"):
            # Question text
            question_text = st.text_area(
                "질문 내용 *",
                placeholder="질문을 입력하세요...",
                help="질문의 내용을 입력하세요."
            )
            
            # Question type
            question_types = get_question_types()
            selected_type = st.selectbox(
                "질문 유형 *",
                options=[qt['value'] for qt in question_types],
                format_func=lambda x: next(qt['label'] for qt in question_types if qt['value'] == x)
            )
            
            # Options for choice questions
            options_list = []
            if selected_type in ['single_choice', 'multiple_choice']:
                st.subheader("선택지 (최소 2개)")
                
                # Default options
                option1 = st.text_input("선택지 1 *", placeholder="첫 번째 선택지")
                option2 = st.text_input("선택지 2 *", placeholder="두 번째 선택지")
                
                if option1.strip():
                    options_list.append(option1.strip())
                if option2.strip():
                    options_list.append(option2.strip())
                
                # Additional options
                num_additional = st.number_input("추가 선택지 개수", min_value=0, max_value=10, value=0)
                for i in range(num_additional):
                    option_value = st.text_input(f"추가 선택지 {i+1}", key=f"add_option_{i}")
                    if option_value.strip():
                        options_list.append(option_value.strip())
            
            # Multiline option for text input
            multiline = False
            if selected_type == 'text_input':
                multiline = st.checkbox("여러 줄 입력 허용")
            
            # Required option
            required = st.checkbox("필수 항목", value=True)
            
            # Submit button
            if st.form_submit_button("➕ 질문 추가", type="primary"):
                # Prepare question data
                question_data = {
                    'text': question_text,
                    'type': selected_type,
                    'required': required
                }
                
                if selected_type in ['single_choice', 'multiple_choice']:
                    question_data['options'] = options_list
                elif selected_type == 'text_input':
                    question_data['multiline'] = multiline
                
                # Validate
                errors = validate_question_data(question_data)
                
                if errors:
                    for error in errors:
                        st.error(error)
                else:
                    if add_question(question_data):
                        st.success("새 질문이 성공적으로 추가되었습니다!")
                        st.rerun()
                    else:
                        st.error("질문 추가 중 오류가 발생했습니다.")

def get_question_type_label(question_type: str) -> str:
    """Get Korean label for question type"""
    type_labels = {
        'single_choice': '단일 선택',
        'multiple_choice': '다중 선택',
        'text_input': '텍스트 입력'
    }
    return type_labels.get(question_type, question_type)

def main():
    """Main application"""
    # Sidebar navigation
    st.sidebar.title("🔍 네비게이션")
    
    # Page selection
    if st.sidebar.button("📋 설문조사", use_container_width=True):
        st.session_state.page = 'survey'
        st.session_state.editing_question = None
    
    if st.sidebar.button("📊 결과 보기", use_container_width=True):
        st.session_state.page = 'results'
        st.session_state.editing_question = None
    
    if st.sidebar.button("⚙️ 관리자", use_container_width=True):
        st.session_state.page = 'admin'
        st.session_state.editing_question = None
    
    st.sidebar.markdown("---")
    
    # Display current page info
    page_info = {
        'survey': '설문조사',
        'results': '결과 보기',
        'admin': '관리자'
    }
    current_page = page_info.get(st.session_state.page, '설문조사')
    st.sidebar.info(f"현재 페이지: {current_page}")
    
    # Response count in sidebar
    response_count = get_response_count()
    st.sidebar.metric("총 참여자 수", response_count)
    
    # Render selected page
    if st.session_state.page == 'survey':
        render_survey_page()
    elif st.session_state.page == 'results':
        render_results_page()
    elif st.session_state.page == 'admin':
        render_admin_page()

if __name__ == "__main__":
    main()
