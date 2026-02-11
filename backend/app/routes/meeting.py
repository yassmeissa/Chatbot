from flask import request, session, jsonify
from functools import wraps
from datetime import datetime
from app.routes import meeting_bp
from app.google_calendar import GoogleCalendarManager
from app.logger import setup_logger
from google.oauth2.credentials import Credentials

logger = setup_logger(__name__)


def require_auth(f):
    """Decorator to require authentication"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('user_authenticated'):
            return jsonify({'error': 'Unauthorized'}), 401
        return f(*args, **kwargs)
    return decorated_function


def get_credentials():
    """Get Google credentials from session"""
    token_data = session.get('google_token')
    if not token_data:
        return None
    
    credentials = Credentials(
        token=token_data.get('token'),
        refresh_token=token_data.get('refresh_token'),
        token_uri=token_data.get('token_uri'),
        client_id=token_data.get('client_id'),
        client_secret=token_data.get('client_secret'),
        scopes=token_data.get('scopes')
    )
    
    return credentials


@meeting_bp.route('', methods=['GET'])
@require_auth
def get_meetings():
    """Get all upcoming meetings"""
    try:
        manager = GoogleCalendarManager()
        credentials = get_credentials()
        
        if not credentials:
            return jsonify({'error': 'No credentials found'}), 401
        
        service = manager.build_service(credentials)
        events = manager.get_events(service, max_results=int(request.args.get('limit', 10)))
        
        return jsonify({'events': events}), 200
    
    except Exception as e:
        logger.error(f"Error getting meetings: {str(e)}")
        return jsonify({'error': str(e)}), 500


@meeting_bp.route('', methods=['POST'])
@require_auth
def create_meeting():
    """Create a new meeting"""
    try:
        data = request.get_json()
        
        required_fields = ['title', 'start_time', 'end_time']
        if not all(field in data for field in required_fields):
            return jsonify({'error': 'Missing required fields'}), 400
        
        manager = GoogleCalendarManager()
        credentials = get_credentials()
        
        if not credentials:
            return jsonify({'error': 'No credentials found'}), 401
        
        service = manager.build_service(credentials)
        
        # Check for conflicts
        start_time = datetime.fromisoformat(data['start_time'])
        end_time = datetime.fromisoformat(data['end_time'])
        
        conflicts = manager.check_conflict(service, start_time, end_time)
        
        if conflicts:
            return jsonify({
                'error': 'Conflicts detected',
                'conflicts': conflicts
            }), 409
        
        # Create event
        event = manager.create_event(
            service,
            title=data['title'],
            description=data.get('description', ''),
            start_time=start_time,
            end_time=end_time,
            attendees=data.get('attendees', [])
        )
        
        logger.info(f"Meeting created: {event['id']}")
        return jsonify({'event': event}), 201
    
    except Exception as e:
        logger.error(f"Error creating meeting: {str(e)}")
        return jsonify({'error': str(e)}), 500


@meeting_bp.route('/<event_id>', methods=['PUT'])
@require_auth
def update_meeting(event_id):
    """Update an existing meeting"""
    try:
        data = request.get_json()
        
        manager = GoogleCalendarManager()
        credentials = get_credentials()
        
        if not credentials:
            return jsonify({'error': 'No credentials found'}), 401
        
        service = manager.build_service(credentials)
        
        # Update event
        event = manager.update_event(
            service,
            event_id,
            title=data.get('title'),
            description=data.get('description'),
            start_time=datetime.fromisoformat(data['start_time']) if 'start_time' in data else None,
            end_time=datetime.fromisoformat(data['end_time']) if 'end_time' in data else None,
            attendees=data.get('attendees')
        )
        
        logger.info(f"Meeting updated: {event_id}")
        return jsonify({'event': event}), 200
    
    except Exception as e:
        logger.error(f"Error updating meeting: {str(e)}")
        return jsonify({'error': str(e)}), 500


@meeting_bp.route('/<event_id>', methods=['DELETE'])
@require_auth
def delete_meeting(event_id):
    """Delete a meeting"""
    try:
        manager = GoogleCalendarManager()
        credentials = get_credentials()
        
        if not credentials:
            return jsonify({'error': 'No credentials found'}), 401
        
        service = manager.build_service(credentials)
        manager.delete_event(service, event_id)
        
        logger.info(f"Meeting deleted: {event_id}")
        return jsonify({'message': 'Meeting deleted successfully'}), 200
    
    except Exception as e:
        logger.error(f"Error deleting meeting: {str(e)}")
        return jsonify({'error': str(e)}), 500


@meeting_bp.route('/<event_id>/conflicts', methods=['GET'])
@require_auth
def check_conflicts(event_id):
    """Check for conflicts for a specific time"""
    try:
        data = request.get_json() or {}
        
        if 'start_time' not in data or 'end_time' not in data:
            return jsonify({'error': 'Missing start_time or end_time'}), 400
        
        manager = GoogleCalendarManager()
        credentials = get_credentials()
        
        if not credentials:
            return jsonify({'error': 'No credentials found'}), 401
        
        service = manager.build_service(credentials)
        
        start_time = datetime.fromisoformat(data['start_time'])
        end_time = datetime.fromisoformat(data['end_time'])
        
        conflicts = manager.check_conflict(service, start_time, end_time)
        
        return jsonify({'conflicts': conflicts}), 200
    
    except Exception as e:
        logger.error(f"Error checking conflicts: {str(e)}")
        return jsonify({'error': str(e)}), 500


@meeting_bp.route('/test/create', methods=['POST'])
def test_create_meeting():
    """Test endpoint to create a meeting without authentication"""
    try:
        data = request.get_json()
        
        required_fields = ['title', 'start_time', 'end_time']
        if not all(field in data for field in required_fields):
            return jsonify({'error': 'Missing required fields: title, start_time, end_time'}), 400
        
        # Note: This would require valid Google credentials
        # For testing, we'll just return a mock response
        logger.info(f"Test meeting creation requested: {data['title']}")
        
        return jsonify({
            'success': True,
            'message': 'Meeting creation request received',
            'meeting': {
                'title': data['title'],
                'start_time': data['start_time'],
                'end_time': data['end_time'],
                'attendees': data.get('attendees', []),
                'note': 'To actually create in Google Calendar, configure OAuth2 credentials'
            }
        }), 200
    
    except Exception as e:
        logger.error(f"Error in test meeting creation: {str(e)}")
        return jsonify({'error': str(e)}), 500
