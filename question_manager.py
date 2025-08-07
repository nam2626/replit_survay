"""
Question management functions for dynamic survey configuration
"""
import json
import os
from typing import List, Dict, Any

QUESTIONS_FILE = 'survey_questions.json'

def load_questions() -> List[Dict[str, Any]]:
    """Load questions from JSON file"""
    try:
        if os.path.exists(QUESTIONS_FILE):
            with open(QUESTIONS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
    except Exception as e:
        print(f"Error loading questions: {e}")
        return []

def save_questions(questions: List[Dict[str, Any]]) -> bool:
    """Save questions to JSON file"""
    try:
        with open(QUESTIONS_FILE, 'w', encoding='utf-8') as f:
            json.dump(questions, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"Error saving questions: {e}")
        return False

def add_question(question_data: Dict[str, Any]) -> bool:
    """Add a new question"""
    questions = load_questions()
    questions.append(question_data)
    return save_questions(questions)

def update_question(index: int, question_data: Dict[str, Any]) -> bool:
    """Update an existing question"""
    questions = load_questions()
    if 0 <= index < len(questions):
        questions[index] = question_data
        return save_questions(questions)
    return False

def delete_question(index: int) -> bool:
    """Delete a question"""
    questions = load_questions()
    if 0 <= index < len(questions):
        questions.pop(index)
        return save_questions(questions)
    return False

def get_question_types() -> List[Dict[str, str]]:
    """Get available question types"""
    return [
        {'value': 'single_choice', 'label': '단일 선택'},
        {'value': 'multiple_choice', 'label': '다중 선택'},
        {'value': 'text_input', 'label': '텍스트 입력'}
    ]

def validate_question_data(question_data: Dict[str, Any]) -> List[str]:
    """Validate question data"""
    errors = []
    
    if not question_data.get('text', '').strip():
        errors.append("질문 내용은 필수입니다.")
    
    question_type = question_data.get('type')
    if question_type not in ['single_choice', 'multiple_choice', 'text_input']:
        errors.append("올바른 질문 유형을 선택해주세요.")
    
    if question_type in ['single_choice', 'multiple_choice']:
        options = question_data.get('options', [])
        if not options or len(options) < 2:
            errors.append("선택형 질문은 최소 2개의 선택지가 필요합니다.")
        
        # Check for empty options
        if any(not option.strip() for option in options):
            errors.append("선택지는 비워둘 수 없습니다.")
    
    return errors

def create_default_questions():
    """Create default questions if no questions exist"""
    if not os.path.exists(QUESTIONS_FILE):
        default_questions = [
            {
                'text': '연령대를 선택해주세요.',
                'type': 'single_choice',
                'options': ['10대', '20대', '30대', '40대', '50대', '60대 이상'],
                'required': True
            },
            {
                'text': '성별을 선택해주세요.',
                'type': 'single_choice',
                'options': ['남성', '여성', '기타', '답변 안함'],
                'required': True
            },
            {
                'text': '관심 있는 분야를 모두 선택해주세요.',
                'type': 'multiple_choice',
                'options': ['기술/IT', '디자인', '마케팅', '영업', '경영/전략', '교육', '의료/건강', '문화/예술', '기타'],
                'required': True
            },
            {
                'text': '현재 직업을 입력해주세요.',
                'type': 'text_input',
                'required': True,
                'multiline': False
            },
            {
                'text': '추가 의견이나 제안사항이 있으시면 자유롭게 작성해주세요.',
                'type': 'text_input',
                'required': False,
                'multiline': True
            }
        ]
        save_questions(default_questions)