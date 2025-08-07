"""
Custom styling for the Streamlit application
"""
import streamlit as st

def apply_custom_styles():
    """Apply custom CSS styles to the Streamlit app"""
    
    custom_css = """
    <style>
    /* Import font */
    @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;700&display=swap');
    
    /* Main container styling */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    
    /* Custom button styling */
    .stButton > button {
        background-color: #BC0000;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        font-weight: 500;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        background-color: #CB3535;
        box-shadow: 0 4px 8px rgba(188, 0, 0, 0.2);
    }
    
    /* Form styling */
    .stForm {
        border: 2px solid #FFB5B5;
        border-radius: 12px;
        padding: 1.5rem;
        background-color: #FAFAFA;
    }
    
    /* Radio button styling */
    .stRadio > div {
        background-color: white;
        border-radius: 8px;
        padding: 0.5rem;
        border: 1px solid #FFB5B5;
    }
    
    /* Checkbox styling */
    .stCheckbox > div {
        background-color: white;
        border-radius: 6px;
        padding: 0.25rem;
        margin: 0.25rem 0;
    }
    
    /* Text input styling */
    .stTextInput > div > div > input {
        border: 2px solid #FFB5B5;
        border-radius: 8px;
        padding: 0.5rem;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #BC0000;
        box-shadow: 0 0 0 3px rgba(188, 0, 0, 0.1);
    }
    
    /* Text area styling */
    .stTextArea > div > div > textarea {
        border: 2px solid #FFB5B5;
        border-radius: 8px;
        padding: 0.5rem;
    }
    
    .stTextArea > div > div > textarea:focus {
        border-color: #BC0000;
        box-shadow: 0 0 0 3px rgba(188, 0, 0, 0.1);
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background-color: #FFB5B5;
    }
    
    /* Metric styling */
    .metric-container {
        background-color: white;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #BC0000;
        margin: 0.5rem 0;
    }
    
    /* Success message styling */
    .stSuccess {
        background-color: #E94A4A;
        color: white;
        border-radius: 8px;
    }
    
    /* Info message styling */
    .stInfo {
        background-color: #FFB5B5;
        border-left: 4px solid #BC0000;
        border-radius: 8px;
    }
    
    /* Warning message styling */
    .stWarning {
        background-color: #CB3535;
        color: white;
        border-radius: 8px;
    }
    
    /* Error message styling */
    .stError {
        background-color: #BC0000;
        color: white;
        border-radius: 8px;
    }
    
    /* Chart container styling */
    .stPlotlyChart {
        background-color: white;
        border-radius: 12px;
        padding: 1rem;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background-color: #FFB5B5;
        border-radius: 8px;
        border: 1px solid #CB3535;
    }
    
    /* Sidebar button styling */
    .css-1d391kg .stButton > button {
        width: 100%;
        background-color: #CB3535;
        color: white;
        border: none;
        border-radius: 8px;
        margin: 0.25rem 0;
    }
    
    .css-1d391kg .stButton > button:hover {
        background-color: #BC0000;
    }
    
    /* Title styling */
    h1 {
        color: #BC0000;
        font-family: 'Noto Sans KR', sans-serif;
        font-weight: 700;
        margin-bottom: 1rem;
    }
    
    h2 {
        color: #CB3535;
        font-family: 'Noto Sans KR', sans-serif;
        font-weight: 600;
    }
    
    h3 {
        color: #E94A4A;
        font-family: 'Noto Sans KR', sans-serif;
        font-weight: 500;
    }
    
    /* Question numbering */
    .question-number {
        background-color: #BC0000;
        color: white;
        padding: 0.25rem 0.5rem;
        border-radius: 50%;
        font-weight: bold;
        margin-right: 0.5rem;
    }
    
    /* Responsive design */
    @media (max-width: 768px) {
        .main .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }
        
        .stForm {
            padding: 1rem;
        }
    }
    </style>
    """
    
    st.markdown(custom_css, unsafe_allow_html=True)

def create_colored_metric(label: str, value: str, color: str = "#BC0000") -> str:
    """Create a colored metric display"""
    return f"""
    <div style="
        background-color: white;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid {color};
        margin: 0.5rem 0;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    ">
        <div style="color: #666; font-size: 0.8rem; margin-bottom: 0.25rem;">{label}</div>
        <div style="color: {color}; font-size: 1.5rem; font-weight: bold;">{value}</div>
    </div>
    """

def create_question_header(number: int, text: str) -> str:
    """Create a styled question header"""
    return f"""
    <div style="
        display: flex;
        align-items: center;
        margin: 1rem 0 0.5rem 0;
        padding: 0.5rem;
        background-color: #FFB5B5;
        border-radius: 8px;
        border-left: 4px solid #BC0000;
    ">
        <span style="
            background-color: #BC0000;
            color: white;
            padding: 0.25rem 0.5rem;
            border-radius: 50%;
            font-weight: bold;
            margin-right: 0.75rem;
            min-width: 2rem;
            text-align: center;
        ">{number}</span>
        <span style="
            font-weight: 600;
            color: #BC0000;
        ">{text}</span>
    </div>
    """
