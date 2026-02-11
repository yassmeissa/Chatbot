import os
import pickle
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow
from googleapiclient import discovery
from datetime import datetime, timedelta
import pytz
from app.logger import setup_logger

logger = setup_logger(__name__)

SCOPES = ['https://www.googleapis.com/auth/calendar']


class GoogleCalendarManager:
    """Manages Google Calendar API interactions"""
    
    def __init__(self):
        self.client_id = os.environ.get('GOOGLE_CLIENT_ID')
        self.client_secret = os.environ.get('GOOGLE_CLIENT_SECRET')
        self.redirect_uri = os.environ.get('GOOGLE_REDIRECT_URI')
    
    def get_auth_flow(self):
        """Create OAuth2 flow"""
        flow = Flow.from_client_secrets_file(
            'credentials.json',
            scopes=SCOPES,
            redirect_uri=self.redirect_uri
        )
        return flow
    
    def get_auth_url(self):
        """Get authorization URL"""
        flow = self.get_auth_flow()
        auth_url, state = flow.authorization_url(
            access_type='offline',
            include_granted_scopes='true'
        )
        return auth_url, state
    
    def exchange_code_for_token(self, code, state=None):
        """Exchange authorization code for token"""
        try:
            flow = self.get_auth_flow()
            flow.fetch_token(code=code)
            credentials = flow.credentials
            
            # Save credentials for later use
            token_data = {
                'token': credentials.token,
                'refresh_token': credentials.refresh_token,
                'token_uri': credentials.token_uri,
                'client_id': credentials.client_id,
                'client_secret': credentials.client_secret,
                'scopes': credentials.scopes
            }
            
            logger.info("Successfully exchanged code for token")
            return token_data
        except Exception as e:
            logger.error(f"Error exchanging code for token: {str(e)}")
            raise
    
    def build_service(self, credentials):
        """Build Google Calendar service"""
        try:
            service = discovery.build('calendar', 'v3', credentials=credentials)
            return service
        except Exception as e:
            logger.error(f"Error building Google Calendar service: {str(e)}")
            raise
    
    def check_conflict(self, service, start_time, end_time, calendar_id='primary'):
        """Check for conflicts in the specified time range"""
        try:
            events_result = service.events().list(
                calendarId=calendar_id,
                timeMin=start_time.isoformat(),
                timeMax=end_time.isoformat(),
                singleEvents=True,
                orderBy='startTime'
            ).execute()
            
            events = events_result.get('items', [])
            conflicts = []
            
            for event in events:
                event_start = datetime.fromisoformat(event['start']['dateTime'].replace('Z', '+00:00'))
                event_end = datetime.fromisoformat(event['end']['dateTime'].replace('Z', '+00:00'))
                
                if (start_time < event_end) and (end_time > event_start):
                    conflicts.append({
                        'title': event.get('title', 'Untitled'),
                        'start': event['start']['dateTime'],
                        'end': event['end']['dateTime']
                    })
            
            logger.info(f"Conflict check completed: {len(conflicts)} conflicts found")
            return conflicts
        
        except Exception as e:
            logger.error(f"Error checking conflicts: {str(e)}")
            raise
    
    def create_event(self, service, title, description, start_time, end_time, 
                     attendees=None, calendar_id='primary'):
        """Create a new event on Google Calendar"""
        try:
            event = {
                'summary': title,
                'description': description,
                'start': {
                    'dateTime': start_time.isoformat(),
                    'timeZone': str(start_time.tzinfo)
                },
                'end': {
                    'dateTime': end_time.isoformat(),
                    'timeZone': str(end_time.tzinfo)
                },
                'reminders': {
                    'useDefault': False,
                    'overrides': [
                        {'method': 'email', 'minutes': 24 * 60},
                        {'method': 'popup', 'minutes': 30}
                    ]
                }
            }
            
            if attendees:
                event['attendees'] = [{'email': email} for email in attendees]
            
            created_event = service.events().insert(
                calendarId=calendar_id,
                body=event,
                sendUpdates='all'
            ).execute()
            
            logger.info(f"Event created: {created_event['id']}")
            return created_event
        
        except Exception as e:
            logger.error(f"Error creating event: {str(e)}")
            raise
    
    def update_event(self, service, event_id, title=None, description=None,
                     start_time=None, end_time=None, attendees=None, calendar_id='primary'):
        """Update an existing event"""
        try:
            event = service.events().get(calendarId=calendar_id, eventId=event_id).execute()
            
            if title:
                event['summary'] = title
            if description:
                event['description'] = description
            if start_time:
                event['start']['dateTime'] = start_time.isoformat()
            if end_time:
                event['end']['dateTime'] = end_time.isoformat()
            if attendees:
                event['attendees'] = [{'email': email} for email in attendees]
            
            updated_event = service.events().update(
                calendarId=calendar_id,
                eventId=event_id,
                body=event,
                sendUpdates='all'
            ).execute()
            
            logger.info(f"Event updated: {updated_event['id']}")
            return updated_event
        
        except Exception as e:
            logger.error(f"Error updating event: {str(e)}")
            raise
    
    def delete_event(self, service, event_id, calendar_id='primary'):
        """Delete an event"""
        try:
            service.events().delete(
                calendarId=calendar_id,
                eventId=event_id,
                sendUpdates='all'
            ).execute()
            
            logger.info(f"Event deleted: {event_id}")
            return True
        
        except Exception as e:
            logger.error(f"Error deleting event: {str(e)}")
            raise
    
    def get_events(self, service, calendar_id='primary', max_results=10):
        """Get upcoming events"""
        try:
            now = datetime.now(pytz.UTC).isoformat()
            events_result = service.events().list(
                calendarId=calendar_id,
                timeMin=now,
                maxResults=max_results,
                singleEvents=True,
                orderBy='startTime'
            ).execute()
            
            events = events_result.get('items', [])
            logger.info(f"Retrieved {len(events)} events")
            return events
        
        except Exception as e:
            logger.error(f"Error retrieving events: {str(e)}")
            raise
