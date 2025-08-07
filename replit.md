# Survey Application

## Overview

This is a Streamlit-based survey application that allows users to submit survey responses and view aggregated results through interactive charts. The application features a Korean-language interface with custom styling and supports multiple question types including single choice, multiple choice, and text input fields. Survey data is stored locally in JSON format, and responses are visualized using Plotly charts.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: Streamlit for web interface
- **Styling**: Custom CSS with Korean font support (Noto Sans KR)
- **Navigation**: Session-based page routing between survey submission and results viewing
- **UI Components**: Forms, buttons, radio buttons, checkboxes, and text inputs with custom red color theme

### Backend Architecture
- **Application Structure**: Modular Python architecture with separation of concerns
- **Core Modules**:
  - `app.py`: Main application entry point and page routing
  - `survey_config.py`: Centralized survey question configuration
  - `data_handler.py`: Data persistence and retrieval operations
  - `chart_generator.py`: Data visualization and chart creation
  - `styles.py`: UI styling and theming

### Data Storage
- **Primary Storage**: Local JSON file (`survey_responses.json`)
- **Data Format**: JSON arrays containing response objects with timestamps and email addresses
- **Data Operations**: File-based CRUD operations for survey responses
- **No Database**: Simple file-based persistence suitable for small-scale deployments

### Survey Configuration System
- **Question Types**: Support for single choice, multiple choice, and text input questions
- **Validation**: Email format validation and required field enforcement
- **Configuration**: Centralized question definitions with type, options, and requirement specifications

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