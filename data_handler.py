"""
Data handling functions for survey responses
"""
import json
import os
from datetime import datetime
from typing import List, Dict, Any

DATA_FILE = 'survey_responses.json'

def save_response(response_data: Dict[str, Any]) -> bool:
    """Save a single survey response to the JSON file"""
    try:
        # Load existing responses
        responses = load_responses()
        
        # Add new response
        responses.append(response_data)
        
        # Save back to file
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(responses, f, ensure_ascii=False, indent=2)
        
        return True
    except Exception as e:
        print(f"Error saving response: {e}")
        return False

def load_responses() -> List[Dict[str, Any]]:
    """Load all survey responses from the JSON file"""
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
    except Exception as e:
        print(f"Error loading responses: {e}")
        return []

def get_response_count() -> int:
    """Get the total number of survey responses"""
    responses = load_responses()
    return len(responses)

def get_responses_by_question(question_key: str) -> List[Any]:
    """Get all responses for a specific question"""
    responses = load_responses()
    question_responses = []
    
    for response in responses:
        if question_key in response['responses']:
            question_data = response['responses'][question_key]
            question_responses.append(question_data['response'])
    
    return question_responses

def get_question_metadata(question_key: str) -> Dict[str, Any]:
    """Get metadata for a specific question"""
    responses = load_responses()
    
    if responses and question_key in responses[0]['responses']:
        return {
            'question': responses[0]['responses'][question_key]['question'],
            'type': responses[0]['responses'][question_key]['type']
        }
    
    return {}

def export_responses_summary() -> Dict[str, Any]:
    """Export a summary of all responses"""
    responses = load_responses()
    
    if not responses:
        return {}
    
    summary = {
        'total_responses': len(responses),
        'date_range': {
            'first': min(response['timestamp'] for response in responses),
            'last': max(response['timestamp'] for response in responses)
        },
        'questions': {}
    }
    
    # Get all unique question keys
    if responses:
        question_keys = responses[0]['responses'].keys()
        
        for question_key in question_keys:
            question_data = get_question_metadata(question_key)
            question_responses = get_responses_by_question(question_key)
            
            summary['questions'][question_key] = {
                'question_text': question_data.get('question', ''),
                'question_type': question_data.get('type', ''),
                'total_responses': len([r for r in question_responses if r]),
                'response_rate': len([r for r in question_responses if r]) / len(responses) * 100
            }
    
    return summary
