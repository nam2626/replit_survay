"""
Survey configuration file containing all survey questions and their types
"""
from question_manager import load_questions, create_default_questions

def get_survey_questions():
    """Get survey questions from dynamic configuration"""
    create_default_questions()  # Create default questions if none exist
    return load_questions()

# For backward compatibility
SURVEY_QUESTIONS = get_survey_questions()
