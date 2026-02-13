from flask import Blueprint, send_file, current_app
import os

static_bp = Blueprint('static', __name__)

@static_bp.route('/chatbot_calendar.html')
def chatbot_calendar():
    """Serve the chatbot calendar interface"""
    file_path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
        'chatbot_calendar.html'
    )
    
    if os.path.exists(file_path):
        return send_file(file_path, mimetype='text/html')
    else:
        return {"error": "File not found"}, 404

@static_bp.route('/')
def index():
    """Redirect to chatbot calendar"""
    file_path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
        'chatbot_calendar.html'
    )
    
    if os.path.exists(file_path):
        return send_file(file_path, mimetype='text/html')
    else:
        return {"error": "Welcome to the Chatbot API. Use /api/chatbot/test to test NLP"}, 200
