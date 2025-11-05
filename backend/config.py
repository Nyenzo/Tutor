"""
Configuration Management for Python Tutor Application

This module handles all configuration settings for different environments
(development, production, testing) using environment variables and dotenv.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """
    Base configuration class.
    
    Contains all default configuration values that can be overridden
    by environment-specific configurations or environment variables.
    """
    
    # Flask Configuration
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    DEBUG = False
    TESTING = False
    
    # Firebase & Firestore Configuration
    FIREBASE_CREDENTIALS_PATH = os.getenv('FIREBASE_CREDENTIALS_PATH', './serviceAccountKey.json')
    FIRESTORE_APP_ID = os.getenv('FIRESTORE_APP_ID', 'python_tutor_app')
    
    # CORS Configuration
    # Split comma-separated origins into a list
    CORS_ORIGINS = os.getenv('CORS_ORIGINS', 'http://localhost:3000,http://localhost:3001,http://localhost:3002,http://localhost:5173').split(',')
    
    # Pagination Settings
    DEFAULT_PAGE_SIZE = 20
    MAX_PAGE_SIZE = 100
    
    # Reminder System Settings
    REMINDER_THRESHOLD_HOURS = 24
    
    # Code Execution Settings
    CODE_EXECUTION_TIMEOUT = 5  # seconds
    MAX_CODE_LENGTH = 10000  # characters


class DevelopmentConfig(Config):
    """
    Development environment configuration.
    
    Enables debug mode and verbose logging for development.
    """
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """
    Production environment configuration.
    
    Disables debug mode and enforces secure settings.
    """
    DEBUG = False
    TESTING = False
    
    # Override with environment variable in production
    SECRET_KEY = os.getenv('SECRET_KEY')
    
    # Validate that SECRET_KEY is set in production
    if not SECRET_KEY:
        raise ValueError("SECRET_KEY must be set in production environment")


class TestingConfig(Config):
    """
    Testing environment configuration.
    
    Enables testing mode and uses in-memory or test databases.
    """
    DEBUG = True
    TESTING = True


# Configuration dictionary for easy access
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}


def get_config(env_name=None):
    """
    Get configuration object for specified environment.
    
    Args:
        env_name (str, optional): Environment name. If None, uses FLASK_ENV.
    
    Returns:
        Config: Configuration object for the specified environment
    """
    if env_name is None:
        env_name = os.getenv('FLASK_ENV', 'default')
    
    return config.get(env_name, config['default'])
