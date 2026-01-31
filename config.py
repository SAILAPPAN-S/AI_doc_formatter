"""
Configuration settings for the AI Document Formatter
"""
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Application configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    UPLOAD_FOLDER = 'uploads'
    OUTPUT_FOLDER = 'outputs'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
    
    # Template configurations
    TEMPLATES = {
        'ieee': {
            'name': 'IEEE Conference/Journal',
            'margins': {'top': 0.75, 'bottom': 1.0, 'left': 0.625, 'right': 0.625},  # inches
            'font': {'name': 'Times New Roman', 'size': 10},
            'title': {'font_size': 24, 'bold': True, 'alignment': 'center'},
            'author': {'font_size': 10, 'alignment': 'center'},
            'abstract': {'font_size': 9, 'italic': True},
            'heading1': {'font_size': 12, 'bold': True},
            'heading2': {'font_size': 10, 'bold': True},
            'paragraph': {'font_size': 10, 'alignment': 'justify'},
            'line_spacing': 1.0,
            'page_numbering': True,
            'header_footer': True
        },
        'acm': {
            'name': 'ACM Conference',
            'margins': {'top': 0.75, 'bottom': 1.0, 'left': 0.75, 'right': 0.75},
            'font': {'name': 'Times New Roman', 'size': 10},
            'title': {'font_size': 18, 'bold': True},
            'author': {'font_size': 10},
            'abstract': {'font_size': 9},
            'heading1': {'font_size': 12, 'bold': True},
            'heading2': {'font_size': 11, 'bold': True},
            'paragraph': {'font_size': 10},
            'line_spacing': 1.0,
            'page_numbering': True,
            'header_footer': False
        },
        'springer': {
            'name': 'Springer',
            'margins': {'top': 1.0, 'bottom': 1.0, 'left': 1.0, 'right': 1.0},
            'font': {'name': 'Times New Roman', 'size': 11},
            'title': {'font_size': 16, 'bold': True},
            'author': {'font_size': 11},
            'abstract': {'font_size': 10, 'italic': True},
            'heading1': {'font_size': 14, 'bold': True},
            'heading2': {'font_size': 12, 'bold': True},
            'paragraph': {'font_size': 11},
            'line_spacing': 1.15,
            'page_numbering': True,
            'header_footer': True
        }
    }
