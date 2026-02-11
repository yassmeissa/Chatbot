from flask import Blueprint

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')
meeting_bp = Blueprint('meeting', __name__, url_prefix='/api/meetings')
chatbot_bp = Blueprint('chatbot', __name__, url_prefix='/api/chatbot')

# Import routes
from app.routes import auth, meeting, chatbot
