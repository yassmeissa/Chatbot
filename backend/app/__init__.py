from flask import Flask
from flask_cors import CORS
from app.config import Config
from app.logger import setup_logger
import os

logger = setup_logger(__name__)


def create_app(config_class=Config):
    """Application factory pattern"""
    # Specify static folder for HTML files
    static_folder = os.path.join(os.path.dirname(os.path.dirname(__file__)))
    app = Flask(__name__, static_folder=static_folder, static_url_path='')
    app.config.from_object(config_class)
    
    # Enable CORS - allow all origins in development
    if app.config['FLASK_ENV'] == 'development':
        CORS(app, resources={r"/api/*": {"origins": "*"}})
    else:
        CORS(app, resources={r"/api/*": {"origins": app.config['CORS_ORIGINS']}})
    
    # Register blueprints
    from app.routes import auth_bp, meeting_bp, chatbot_bp, oauth_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(meeting_bp)
    app.register_blueprint(chatbot_bp)
    app.register_blueprint(oauth_bp)
    
    # Error handlers
    @app.errorhandler(400)
    def bad_request(error):
        return {"error": "Bad request"}, 400
    
    @app.errorhandler(401)
    def unauthorized(error):
        return {"error": "Unauthorized"}, 401
    
    @app.errorhandler(404)
    def not_found(error):
        return {"error": "Not found"}, 404
    
    @app.errorhandler(500)
    def internal_error(error):
        logger.error(f"Internal server error: {error}")
        return {"error": "Internal server error"}, 500
    
    logger.info("Flask app created successfully")
    return app
