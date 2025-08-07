# Survey Application

## Overview

This is a Streamlit-based survey application that allows users to submit survey responses and view aggregated results through interactive charts. The application features a Korean-language interface with custom styling and supports multiple question types including single choice, multiple choice, and text input fields. Survey data is stored locally in JSON format, and responses are visualized using Plotly charts. The application now includes an admin panel for dynamic question management, allowing users to create, edit, and delete survey questions without modifying code.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: Streamlit for web interface
- **Styling**: Custom CSS with Korean font support (Noto Sans KR)
- **Navigation**: Session-based page routing between survey submission, results viewing, and admin panel
- **UI Components**: Forms, buttons, radio buttons, checkboxes, text inputs, tabs, and dynamic question management interface with custom red color theme
- **Admin Interface**: Tabbed interface for question listing, editing, and creation with real-time validation

### Backend Architecture
- **Application Structure**: Modular Python architecture with separation of concerns
- **Core Modules**:
  - `app.py`: Main application entry point with page routing and admin interface
  - `survey_config.py`: Dynamic survey question configuration loader
  - `question_manager.py`: Question CRUD operations and validation
  - `data_handler.py`: Data persistence and retrieval operations
  - `chart_generator.py`: Data visualization and chart creation
  - `styles.py`: UI styling and theming

### Data Storage
- **Primary Storage**: Local JSON files (`survey_responses.json`, `survey_questions.json`)
- **Response Data**: JSON arrays containing response objects with timestamps and email addresses
- **Question Configuration**: JSON array containing dynamic question definitions with types, options, and validation rules
- **Data Operations**: File-based CRUD operations for both survey responses and question management
- **No Database**: Simple file-based persistence suitable for small-scale deployments

### Survey Configuration System
- **Question Types**: Support for single choice, multiple choice, and text input questions
- **Dynamic Management**: Real-time question creation, editing, and deletion through admin interface
- **Validation**: Email format validation, required field enforcement, and question data validation
- **Configuration**: JSON-based question storage with type, options, and requirement specifications
- **Admin Features**: Question reordering, bulk operations, and form validation with error handling

### Visualization System
- **Charting Library**: Plotly for interactive data visualization
- **Chart Types**: Bar charts for single choice, grouped charts for multiple choice responses
- **Color Scheme**: Consistent red-themed color palette matching the application design
- **Data Processing**: Response aggregation and filtering for chart generation

## External Dependencies

### Python Libraries
- **streamlit**: Web application framework for the user interface
- **plotly**: Interactive charting and data visualization library
- **pandas**: Data manipulation and analysis for chart data preparation
- **json**: Built-in library for data serialization and storage
- **re**: Built-in library for email validation using regular expressions
- **datetime**: Built-in library for timestamp generation
- **os**: Built-in library for file system operations

### External Services
- **Google Fonts**: Noto Sans KR font family for Korean language support
- **No External APIs**: Application operates entirely offline with local data storage
- **No Authentication Services**: Simple email collection without external authentication
- **No Cloud Storage**: Local file-based data persistence only