from flask import request, session, jsonify
from functools import wraps
from app.routes import chatbot_bp
from app.chatbot import MeetingChatbot
from app.google_calendar import GoogleCalendarManager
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
    """Test chatbot and create/list/delete calendar events (for development)"""
    try:
        data = request.get_json()
        
        if 'message' not in data:
            return jsonify({'error': 'Message field is required'}), 400
        
        user_message = data['message']
        result = chatbot.process_message(user_message)
        
        logger.info(f"Test message processed - Intent: {result['intent']}")
        
        # Check if user is authenticated
        if not session.get('google_token'):
            result['calendar'] = {
                'success': False,
                'error': 'Not authenticated. Please authorize first: http://localhost:3333/api/auth/login'
            }
            return jsonify(result), 200
        
        manager = GoogleCalendarManager()
        entities = result.get('entities', {})
        
        # Handle CREATE intent
        if result['intent'] == 'create':
            title = entities.get('title', 'Meeting')
            date_str = entities.get('date', 'demain')
            start_time = entities.get('start_time')
            end_time = entities.get('end_time')
            description = entities.get('description')
            
            event_title = title if isinstance(title, str) else ' '.join(title) if isinstance(title, list) else 'Meeting'
            
            calendar_result = manager.create_event_from_token(
                title=event_title,
                date_str=date_str,
                start_time_str=start_time,
                end_time_str=end_time,
                description=description,
                token=session.get('google_token')
            )
            
            result['calendar'] = calendar_result
            
            if calendar_result.get('success'):
                result['message'] = calendar_result.get('message', result['message'])
                logger.info(f"Event created in Google Calendar: {calendar_result.get('event_id')}")
            elif calendar_result.get('conflicts'):
                # Show conflict warning
                result['message'] = calendar_result.get('message', 'Conflit détecté')
                logger.warning(f"Conflict detected when creating event")
        
        # Handle LIST intent
        elif result['intent'] == 'list':
            date_str = entities.get('date')
            
            calendar_result = manager.list_events_from_token(
                date_str=date_str,
                token=session.get('google_token')
            )
            
            result['calendar'] = calendar_result
            
            if calendar_result.get('success'):
                events = calendar_result.get('events', [])
                if events:
                    events_text = "📅 Événements trouvés:\n"
                    for event in events:
                        events_text += f"\n• {event['title']}\n  {event['start']}"
                    result['message'] = events_text
                else:
                    result['message'] = calendar_result.get('message', 'Aucun événement trouvé')
        
        # Handle CANCEL intent
        elif result['intent'] == 'cancel':
            title = entities.get('title', 'Meeting')
            date_str = entities.get('date')
            
            # Check if user wants to delete ALL events (using keywords like "toutes", "tous", "all")
            message_lower = user_message.lower()
            delete_all_keywords = ['toutes', 'tous', 'tout', 'all']
            is_delete_all = any(keyword in message_lower for keyword in delete_all_keywords)
            
            # If user says "toutes mes réunions", use "toutes" as the title to trigger delete_all logic
            if is_delete_all:
                event_title = 'toutes'
            else:
                event_title = title if isinstance(title, str) else ' '.join(title) if isinstance(title, list) else 'Meeting'
            
            calendar_result = manager.delete_event_from_token(
                event_title=event_title,
                date_str=date_str,
                token=session.get('google_token')
            )
            
            result['calendar'] = calendar_result
            
            if calendar_result.get('success'):
                result['message'] = calendar_result.get('message', result['message'])
                logger.info(f"Event(s) deleted from Google Calendar")
        
        return jsonify(result), 200
    
    except Exception as e:
        logger.error(f"Error processing test message: {str(e)}")
        return jsonify({'error': str(e)}), 500
