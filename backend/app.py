"""
Flask Application - Python Tutor API

Main application file that initializes Flask, registers routes,
and configures middleware.
"""

from flask import Flask, jsonify
from flask_cors import CORS
import logging
import os

from config import get_config
from services.firestore_service import FirestoreService
from routes import (
    courses_bp,
    lessons_bp,
    progress_bp,
    practicals_bp,
    quizzes_bp,
    flashcards_bp,
    init_progress_service,
    init_flashcard_service
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def create_app(config_name='development'):
    """
    Application factory pattern.
    
    Creates and configures the Flask application.
    
    Args:
        config_name: Configuration to use ('development', 'production', 'testing')
    
    Returns:
        Flask: Configured Flask application
    """
    # Create Flask app
    app = Flask(__name__)
    
    # Load configuration
    config = get_config(config_name)
    app.config.from_object(config)
    
    logger.info(f"Starting Flask app with {config_name} configuration")
    
    # Configure CORS
    cors_origins = config.CORS_ORIGINS if isinstance(config.CORS_ORIGINS, list) else config.CORS_ORIGINS.split(',') if config.CORS_ORIGINS else '*'
    CORS(app, origins=cors_origins)
    logger.info(f"CORS configured for origins: {cors_origins}")
    
    # Initialize Firestore
    try:
        firestore_service = FirestoreService()
        firestore_service.initialize(config.FIREBASE_CREDENTIALS_PATH)
        logger.info("Firestore initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize Firestore: {str(e)}")
        raise
    
    # Initialize services that need app_id
    app_id = config.FIRESTORE_APP_ID
    init_progress_service(app_id)
    init_flashcard_service(app_id)
    # Initialize grader service wiring (progress service injected)
    try:
        from routes.grader import init_grader_service
        from services.progress_service import ProgressService
        init_grader_service(ProgressService(app_id))
        app.register_blueprint(__import__('routes.grader', fromlist=['grader']).grader_bp)
        logger.info('Grader routes initialized')
    except Exception:
        logger.exception('Failed to initialize grader routes (non-fatal)')
    logger.info(f"Initialized services with app_id: {app_id}")
    
    # Register blueprints
    app.register_blueprint(courses_bp)
    app.register_blueprint(lessons_bp)
    app.register_blueprint(progress_bp)
    app.register_blueprint(practicals_bp)
    app.register_blueprint(quizzes_bp)
    app.register_blueprint(flashcards_bp)
    logger.info("All route blueprints registered")
    
    # Root endpoint
    @app.route('/')
    def index():
        """
        Root endpoint - API information.
        """
        return jsonify({
            'name': 'Python Tutor API',
            'version': '1.0.0',
            'status': 'running',
            'endpoints': {
                'courses': '/api/courses',
                'lessons': '/api/lessons',
                'progress': '/api/progress',
                'practicals': '/api/practicals',
                'quizzes': '/api/quizzes',
                'flashcards': '/api/flashcards'
            },
            'documentation': '/api/docs'  # TODO: Add API documentation
        })
    
    # Health check endpoint
    @app.route('/health')
    def health():
        """
        Health check endpoint for monitoring.
        """
        return jsonify({
            'status': 'healthy',
            'service': 'Python Tutor API'
        }), 200
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors."""
        return jsonify({
            'success': False,
            'error': {
                'code': 'NOT_FOUND',
                'message': 'The requested resource was not found'
            }
        }), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors."""
        logger.error(f"Internal server error: {str(error)}")
        return jsonify({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An internal server error occurred'
            }
        }), 500
    
    @app.errorhandler(Exception)
    def handle_exception(error):
        """Handle uncaught exceptions."""
        logger.error(f"Uncaught exception: {str(error)}", exc_info=True)
        return jsonify({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An unexpected error occurred'
            }
        }), 500
    
    logger.info("Flask application created successfully")
    return app


if __name__ == '__main__':
    """
    Run the application.
    
    For development only. In production, use a WSGI server like Gunicorn.
    
    Example:
        python app.py
    """
    # Get environment
    env = os.environ.get('FLASK_ENV', 'development')
    
    # Create app
    app = create_app(env)
    
    # Get port from environment or config
    port = int(os.environ.get('PORT', 5000))
    
    # Run app
    logger.info(f"Starting development server on port {port}")
    app.run(
        host='0.0.0.0',
        port=port,
        debug=(env == 'development')
    )
