"""
Chart generation functions using Plotly
"""
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
from collections import Counter
from typing import List, Dict, Any
from data_handler import get_responses_by_question, get_question_metadata

# Custom color palette
COLORS = {
    'primary': '#BC0000',
    'secondary': '#CB3535',
    'tertiary': '#E94A4A',
    'light': '#FFB5B5'
}

COLOR_SEQUENCE = [COLORS['primary'], COLORS['secondary'], COLORS['tertiary'], COLORS['light']]

def create_single_choice_chart(question_key: str, responses: List[str]):
    """Create a bar chart for single choice questions"""
    # Filter out empty responses
    filtered_responses = [r for r in responses if r]
    
    if not filtered_responses:
        return None
    
    # Count responses
    response_counts = Counter(filtered_responses)
    
    # Create DataFrame
    df = pd.DataFrame(list(response_counts.items()), columns=['response', 'count'])
    
    # Create bar chart
    fig = px.bar(
        df, 
        x='response', 
        y='count',
        title=f"응답 분포",
        color_discrete_sequence=[COLORS['primary']]
    )
    
    # Update layout
    fig.update_layout(
        xaxis_title="응답",
        yaxis_title="응답 수",
        showlegend=False,
        plot_bgcolor='white',
        paper_bgcolor='white'
    )
    
    # Add value labels on bars
    fig.update_traces(texttemplate='%{y}', textposition='outside')
    
    return fig

def create_multiple_choice_chart(question_key: str, responses: List[List[str]]):
    """Create a horizontal bar chart for multiple choice questions"""
    # Flatten all responses and count
    all_choices = []
    for response_list in responses:
        if response_list:  # Skip empty responses
            all_choices.extend(response_list)
    
    if not all_choices:
        return None
    
    choice_counts = Counter(all_choices)
    
    # Create DataFrame
    df = pd.DataFrame(list(choice_counts.items()), columns=['choice', 'count'])
    df = df.sort_values('count', ascending=True)
    
    # Create horizontal bar chart
    fig = px.bar(
        df, 
        x='count', 
        y='choice',
        orientation='h',
        title=f"선택 빈도",
        color_discrete_sequence=[COLORS['secondary']]
    )
    
    # Update layout
    fig.update_layout(
        xaxis_title="선택 횟수",
        yaxis_title="선택 항목",
        showlegend=False,
        plot_bgcolor='white',
        paper_bgcolor='white'
    )
    
    # Add value labels on bars
    fig.update_traces(texttemplate='%{x}', textposition='outside')
    
    return fig

def create_text_analysis_chart(question_key: str, responses: List[str]):
    """Create a simple analysis chart for text responses"""
    # Filter out empty responses
    filtered_responses = [r for r in responses if r and r.strip()]
    
    if not filtered_responses:
        return None
    
    # Calculate basic statistics
    response_lengths = [len(response) for response in filtered_responses]
    word_counts = [len(response.split()) for response in filtered_responses]
    
    # Create subplot with two charts
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=('응답 길이 분포', '단어 수 분포'),
        specs=[[{"secondary_y": False}, {"secondary_y": False}]]
    )
    
    # Response length histogram
    fig.add_trace(
        go.Histogram(x=response_lengths, name='글자 수', marker_color=COLORS['tertiary']),
        row=1, col=1
    )
    
    # Word count histogram
    fig.add_trace(
        go.Histogram(x=word_counts, name='단어 수', marker_color=COLORS['light']),
        row=1, col=2
    )
    
    # Update layout
    fig.update_layout(
        title_text="텍스트 응답 분석",
        showlegend=False,
        plot_bgcolor='white',
        paper_bgcolor='white'
    )
    
    return fig

def generate_charts(responses: List[Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    """Generate all charts for survey responses"""
    charts = {}
    
    if not responses:
        return charts
    
    # Get all question keys from first response
    question_keys = responses[0]['responses'].keys()
    
    for question_key in question_keys:
        question_metadata = get_question_metadata(question_key)
        question_responses = get_responses_by_question(question_key)
        
        question_type = question_metadata.get('type')
        question_text = question_metadata.get('question', '')
        
        chart = None
        stats = {}
        
        if question_type == 'single_choice':
            chart = create_single_choice_chart(question_key, question_responses)
            # Calculate statistics
            filtered_responses = [r for r in question_responses if r]
            response_counts = Counter(filtered_responses)
            if response_counts:
                most_common = response_counts.most_common(1)[0]
                stats = {
                    '총 응답 수': len(filtered_responses),
                    '가장 많은 응답': f"{most_common[0]} ({most_common[1]}회)",
                    '응답률': f"{len(filtered_responses) / len(responses) * 100:.1f}%"
                }
        
        elif question_type == 'multiple_choice':
            chart = create_multiple_choice_chart(question_key, question_responses)
            # Calculate statistics
            all_choices = []
            valid_responses = 0
            for response_list in question_responses:
                if response_list:
                    all_choices.extend(response_list)
                    valid_responses += 1
            
            if all_choices:
                choice_counts = Counter(all_choices)
                most_common = choice_counts.most_common(1)[0]
                stats = {
                    '총 응답 수': valid_responses,
                    '총 선택 수': len(all_choices),
                    '가장 많이 선택된 항목': f"{most_common[0]} ({most_common[1]}회)",
                    '평균 선택 개수': f"{len(all_choices) / valid_responses:.1f}개" if valid_responses > 0 else "0개"
                }
        
        elif question_type == 'text_input':
            chart = create_text_analysis_chart(question_key, question_responses)
            # Calculate statistics
            filtered_responses = [r for r in question_responses if r and r.strip()]
            if filtered_responses:
                response_lengths = [len(response) for response in filtered_responses]
                word_counts = [len(response.split()) for response in filtered_responses]
                stats = {
                    '총 응답 수': len(filtered_responses),
                    '평균 글자 수': f"{sum(response_lengths) / len(response_lengths):.1f}자",
                    '평균 단어 수': f"{sum(word_counts) / len(word_counts):.1f}개",
                    '가장 긴 응답': f"{max(response_lengths)}자",
                    '가장 짧은 응답': f"{min(response_lengths)}자"
                }
        
        charts[question_key] = {
            'question': question_text,
            'type': question_type,
            'chart': chart,
            'stats': stats
        }
    
    return charts
