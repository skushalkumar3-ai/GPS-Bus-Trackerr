import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Base configuration"""
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-dev')
    DEBUG = True
    SOCKETIO_MESSAGE_QUEUE = None
    CORS_ALLOWED_ORIGINS = ["*"]

class DevelopmentConfig(Config):
    """Development environment settings"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Production environment settings"""
    DEBUG = False
    TESTING = False
    SECRET_KEY = os.getenv('SECRET_KEY')

class TestingConfig(Config):
    """Testing environment settings"""
    TESTING = True
    DEBUG = True

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}