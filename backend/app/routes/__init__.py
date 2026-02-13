from flask import Blueprint

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')
meeting_bp = Blueprint('meeting', __name__, url_prefix='/api/meetings')
chatbot_bp = Blueprint('chatbot', __name__, url_prefix='/api/chatbot')

# Import routes (this will populate the blueprints with routes)
from app.routes import auth, meeting, chatbot

# OAuth blueprint is defined in oauth.py
from app.routes.oauth import oauth_bp
