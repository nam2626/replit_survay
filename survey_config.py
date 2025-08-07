"""
Survey configuration file containing all survey questions and their types
"""

SURVEY_QUESTIONS = [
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
        'text': '관심 있는 분야를 모두 선택해주세요. (복수 선택 가능)',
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
        'text': '우리 서비스에 대한 만족도를 선택해주세요.',
        'type': 'single_choice',
        'options': ['매우 만족', '만족', '보통', '불만족', '매우 불만족'],
        'required': True
    },
    {
        'text': '선호하는 연락 방법을 모두 선택해주세요.',
        'type': 'multiple_choice',
        'options': ['이메일', '전화', 'SMS', '카카오톡', '기타 메신저'],
        'required': False
    },
    {
        'text': '추가 의견이나 제안사항이 있으시면 자유롭게 작성해주세요.',
        'type': 'text_input',
        'required': False,
        'multiline': True
    },
    {
        'text': '향후 유사한 설문조사 참여 의향이 있으십니까?',
        'type': 'single_choice',
        'options': ['적극 참여하고 싶음', '참여할 의향 있음', '상황에 따라', '참여하고 싶지 않음'],
        'required': False
    }
]
