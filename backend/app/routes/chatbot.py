from flask import request, session, jsonify
from functools import wraps
from app.routes import chatbot_bp
from app.chatbot import MeetingChatbot
from app.logger import setup_logger

logger = setup_logger(__name__)

# Initialize chatbot
chatbot = MeetingChatbot()


def require_auth(f):
    """Decorator to require authentication"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('user_authenticated'):
            return jsonify({'error': 'Unauthorized'}), 401
        return f(*args, **kwargs)
    return decorated_function


@chatbot_bp.route('/message', methods=['POST'])
@require_auth
def process_message():
    """Process user message"""
    try:
        data = request.get_json()
        
        if 'message' not in data:
            return jsonify({'error': 'Message field is required'}), 400
        
        user_message = data['message']
        result = chatbot.process_message(user_message)
        
        logger.info(f"Message processed - Intent: {result['intent']}")
        
        return jsonify(result), 200
    
    except Exception as e:
        logger.error(f"Error processing message: {str(e)}")
        return jsonify({'error': str(e)}), 500


@chatbot_bp.route('/help', methods=['GET'])
def get_help():
    """Get chatbot help"""
    try:
        help_text = chatbot.generate_response('help')
        
        return jsonify({'help': help_text}), 200
    
    except Exception as e:
        logger.error(f"Error getting help: {str(e)}")
        return jsonify({'error': str(e)}), 500


@chatbot_bp.route('/test', methods=['POST'])
def test_message():
    """Test chatbot without authentication (for development)"""
    try:
        data = request.get_json()
        
        if 'message' not in data:
            return jsonify({'error': 'Message field is required'}), 400
        
        user_message = data['message']
        result = chatbot.process_message(user_message)
        
        logger.info(f"Test message processed - Intent: {result['intent']}")
        
        return jsonify(result), 200
    
    except Exception as e:
        logger.error(f"Error processing test message: {str(e)}")
        return jsonify({'error': str(e)}), 500
