import os
import json
from datetime import datetime, timedelta
import pytz
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from app.logger import setup_logger

logger = setup_logger(__name__)

class CalendarService:
    """Service to interact with Google Calendar using OAuth2"""
    
    def __init__(self):
        self.calendar_email = os.environ.get('CALENDAR_EMAIL', 'primary')
        self.credentials = self._get_credentials()
        if self.credentials:
            self.service = build('calendar', 'v3', credentials=self.credentials)
        else:
            self.service = None
    
    def _get_credentials(self):
        """Get OAuth2 credentials from token.json file"""
        try:
            token_path = os.path.join(
                os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
                'token.json'
            )
            
            if not os.path.exists(token_path):
                logger.warning(f"Token file not found at {token_path}")
                return None
            
            with open(token_path, 'r') as f:
                token_data = json.load(f)
            
            credentials = Credentials(
                token=token_data.get('token'),
                refresh_token=token_data.get('refresh_token'),
                token_uri=token_data.get('token_uri'),
                client_id=token_data.get('client_id'),
                client_secret=token_data.get('client_secret'),
                scopes=token_data.get('scopes', ['https://www.googleapis.com/auth/calendar'])
            )
            
            logger.info("Credentials loaded from token.json")
            return credentials
        
        except Exception as e:
            logger.error(f"Error getting credentials: {str(e)}")
            return None
    
    def _parse_date(self, date_str):
        """Parse relative dates like 'demain', 'aujourd'hui', etc."""
        today = datetime.now(pytz.timezone('Europe/Paris')).date()
        
        date_str = date_str.lower().strip()
        
        # Handle relative dates
        if date_str == 'demain' or date_str == 'tomorrow':
            return today + timedelta(days=1)
        elif date_str == 'aujourd\'hui' or date_str == 'aujourd hui' or date_str == 'today':
            return today
        elif 'dans' in date_str:
            # Parse "dans 3 jours"
            import re
            match = re.search(r'(\d+)\s+(jour|jours)', date_str)
            if match:
                days = int(match.group(1))
                return today + timedelta(days=days)
        
        # Handle day names
        day_names = {
            'lundi': 0, 'monday': 0,
            'mardi': 1, 'tuesday': 1,
            'mercredi': 2, 'wednesday': 2,
            'jeudi': 3, 'thursday': 3,
            'vendredi': 4, 'friday': 4,
            'samedi': 5, 'saturday': 5,
            'dimanche': 6, 'sunday': 6,
        }
        
        if date_str in day_names:
            target_day = day_names[date_str]
            current_day = today.weekday()
            days_ahead = target_day - current_day
            if days_ahead <= 0:
                days_ahead += 7
            return today + timedelta(days=days_ahead)
        
        # Try to parse numeric dates (dd/mm or dd-mm)
        import re
        match = re.match(r'(\d{1,2})[/-](\d{1,2})', date_str)
        if match:
            day, month = int(match.group(1)), int(match.group(2))
            year = today.year
            try:
                return datetime(year, month, day).date()
            except ValueError:
                pass
        
        return today
    
    def _parse_time(self, time_str):
        """Parse time strings like '14h30', '14:30', '2:30pm'"""
        if not time_str:
            return None
        
        time_str = time_str.lower().strip()
        import re
        
        # Handle French format: 14h30, 14h, 2h30
        match = re.match(r'(\d{1,2})h(\d{2})?', time_str)
        if match:
            hour = int(match.group(1))
            minute = int(match.group(2)) if match.group(2) else 0
            return f"{hour:02d}:{minute:02d}:00"
        
        # Handle 24-hour format: 14:30, 14:30:00
        match = re.match(r'(\d{1,2}):(\d{2})(?::(\d{2}))?', time_str)
        if match:
            hour = int(match.group(1))
            minute = int(match.group(2))
            second = int(match.group(3)) if match.group(3) else 0
            return f"{hour:02d}:{minute:02d}:{second:02d}"
        
        return None
    
    def create_event(self, title, date_str, start_time_str=None, end_time_str=None, description=None):
        """Create an event in Google Calendar
        
        Args:
            title: Event title
            date_str: Date string (e.g., 'demain', 'lundi', '13/02')
            start_time_str: Start time (e.g., '14h30', '14:30')
            end_time_str: End time (optional)
            description: Event description
        
        Returns:
            dict with event details or error message
        """
        if not self.service:
            return {
                'success': False,
                'error': 'Google Calendar not authenticated. Please authorize first: http://localhost:3333/oauth/authorize'
            }
        
        try:
            # Parse date and time
            event_date = self._parse_date(date_str)
            start_time = self._parse_time(start_time_str) if start_time_str else '09:00:00'
            
            # Calculate end time (1 hour after start if not specified)
            if end_time_str:
                end_time = self._parse_time(end_time_str)
            else:
                start_hour, start_min = start_time.split(':')[:2]
                end_hour = (int(start_hour) + 1) % 24
                end_time = f"{end_hour:02d}:{start_min}:00"
            
            # Create datetime objects with timezone
            tz = pytz.timezone('Europe/Paris')
            start_datetime = tz.localize(datetime.combine(event_date, datetime.strptime(start_time, '%H:%M:%S').time()))
            end_datetime = tz.localize(datetime.combine(event_date, datetime.strptime(end_time, '%H:%M:%S').time()))
            
            # Build event
            event = {
                'summary': title,
                'description': description or f'Created by Chatbot at {datetime.now()}',
                'start': {
                    'dateTime': start_datetime.isoformat(),
                    'timeZone': 'Europe/Paris',
                },
                'end': {
                    'dateTime': end_datetime.isoformat(),
                    'timeZone': 'Europe/Paris',
                },
                'reminders': {
                    'useDefault': True,
                }
            }
            
            # Create event using Google Calendar API
            created_event = self.service.events().insert(
                calendarId='primary',
                body=event
            ).execute()
            
            logger.info(f"Event created successfully: {created_event.get('id')}")
            return {
                'success': True,
                'event_id': created_event.get('id'),
                'event_link': created_event.get('htmlLink'),
                'message': f"✅ Événement '{title}' créé pour {event_date} à {start_time}"
            }
        
        except Exception as e:
            logger.error(f"Error creating event: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def delete_event(self, event_title, date_str):
        """Delete an event from Google Calendar"""
        # For now, return a placeholder
        return {
            'success': False,
            'message': 'Delete functionality coming soon'
        }
    
    def list_events(self, date_str=None):
        """List events for a specific date or date range"""
        # For now, return a placeholder
        return {
            'success': False,
            'message': 'List functionality coming soon'
        }
