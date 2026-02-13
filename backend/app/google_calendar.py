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
        # Create client config from environment variables
        client_config = {
            "installed": {
                "client_id": self.client_id,
                "client_secret": self.client_secret,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "redirect_uris": [self.redirect_uri]
            }
        }
        
        flow = Flow.from_client_config(
            client_config,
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
                # Handle both dateTime and date fields
                event_start_str = event['start'].get('dateTime', event['start'].get('date'))
                event_end_str = event['end'].get('dateTime', event['end'].get('date'))
                
                if not event_start_str or not event_end_str:
                    continue
                
                try:
                    event_start = datetime.fromisoformat(event_start_str.replace('Z', '+00:00'))
                    event_end = datetime.fromisoformat(event_end_str.replace('Z', '+00:00'))
                    
                    if (start_time < event_end) and (end_time > event_start):
                        conflicts.append({
                            'title': event.get('summary', 'Untitled'),
                            'start': event_start_str,
                            'end': event_end_str
                        })
                except ValueError:
                    continue
            
            logger.info(f"Conflict check completed: {len(conflicts)} conflicts found")
            return conflicts
        
        except Exception as e:
            logger.error(f"Error checking conflicts: {str(e)}")
            return []
    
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
    
    def create_event_from_token(self, title, date_str, start_time_str=None, end_time_str=None, description=None, token=None):
        """Create an event using token data"""
        try:
            if not token:
                raise ValueError("No token provided")
            
            # Create credentials from token data
            credentials = Credentials(
                token=token.get('token'),
                refresh_token=token.get('refresh_token'),
                token_uri=token.get('token_uri'),
                client_id=token.get('client_id'),
                client_secret=token.get('client_secret'),
                scopes=token.get('scopes', SCOPES)
            )
            
            # Build service
            service = self.build_service(credentials)
            
            # Parse date and time
            tz = pytz.timezone('Europe/Paris')
            
            # Handle relative dates
            today = datetime.now(tz).date()
            if date_str.lower() == 'demain':
                event_date = today + timedelta(days=1)
            elif date_str.lower() == 'aujourd\'hui' or date_str.lower() == 'aujourd hui':
                event_date = today
            else:
                event_date = today
            
            # Parse time
            if start_time_str:
                import re
                # Try French format: 14h30 or standard: 14:30
                match = re.match(r'(\d{1,2})[h:](\d{2})?', start_time_str.lower())
                if match:
                    hour = int(match.group(1))
                    minute = int(match.group(2)) if match.group(2) else 0
                    start_dt = tz.localize(datetime.combine(event_date, datetime.min.time().replace(hour=hour, minute=minute)))
                else:
                    start_dt = tz.localize(datetime.combine(event_date, datetime.min.time()))
            else:
                start_dt = tz.localize(datetime.combine(event_date, datetime.min.time().replace(hour=9)))
            
            # Calculate end time
            if end_time_str:
                import re
                match = re.match(r'(\d{1,2})[h:](\d{2})?', end_time_str.lower())
                if match:
                    hour = int(match.group(1))
                    minute = int(match.group(2)) if match.group(2) else 0
                    end_dt = tz.localize(datetime.combine(event_date, datetime.min.time().replace(hour=hour, minute=minute)))
                else:
                    end_dt = start_dt + timedelta(hours=1)
            else:
                end_dt = start_dt + timedelta(hours=1)
            
            # Check for conflicts
            try:
                conflicts = self.check_conflict(service, start_dt, end_dt)
                if conflicts:
                    conflict_list = "\n".join([f"• {c['title']} ({c['start']})" for c in conflicts])
                    return {
                        'success': False,
                        'conflicts': conflicts,
                        'message': f"⚠️ Conflit horaire détecté!\n\nÉvénements qui chevauchent:\n{conflict_list}\n\nVoulez-vous créer l'événement quand même?"
                    }
            except Exception as e:
                logger.warning(f"Could not check conflicts: {str(e)}")
            
            # Create event
            created_event = self.create_event(
                service=service,
                title=title,
                description=description or f'Created by Chatbot',
                start_time=start_dt,
                end_time=end_dt
            )
            
            return {
                'success': True,
                'event_id': created_event.get('id'),
                'event_link': created_event.get('htmlLink'),
                'message': f"✅ Événement '{title}' créé pour {event_date} à {start_time_str or '09:00'}"
            }
        
        except Exception as e:
            logger.error(f"Error creating event from token: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def list_events_from_token(self, date_str=None, token=None):
        """List events for a specific date or date range"""
        try:
            if not token:
                raise ValueError("No token provided")
            
            # Create credentials from token data
            credentials = Credentials(
                token=token.get('token'),
                refresh_token=token.get('refresh_token'),
                token_uri=token.get('token_uri'),
                client_id=token.get('client_id'),
                client_secret=token.get('client_secret'),
                scopes=token.get('scopes', SCOPES)
            )
            
            # Build service
            service = self.build_service(credentials)
            
            # Parse date
            tz = pytz.timezone('Europe/Paris')
            today = datetime.now(tz).date()
            
            if date_str and date_str.lower() == 'demain':
                target_date = today + timedelta(days=1)
                start_of_day = tz.localize(datetime.combine(target_date, datetime.min.time()))
                end_of_day = tz.localize(datetime.combine(target_date, datetime.max.time()))
            elif date_str and 'semaine' in date_str.lower():
                # Get week starting from today
                start_of_day = tz.localize(datetime.combine(today, datetime.min.time()))
                end_of_day = tz.localize(datetime.combine(today + timedelta(days=7), datetime.max.time()))
            else:
                # Today
                start_of_day = tz.localize(datetime.combine(today, datetime.min.time()))
                end_of_day = tz.localize(datetime.combine(today, datetime.max.time()))
            
            # List events
            events_result = service.events().list(
                calendarId='primary',
                timeMin=start_of_day.isoformat(),
                timeMax=end_of_day.isoformat(),
                singleEvents=True,
                orderBy='startTime'
            ).execute()
            
            events = events_result.get('items', [])
            
            if not events:
                date_label = date_str or "aujourd'hui"
                return {
                    'success': True,
                    'events': [],
                    'message': f"Aucun événement trouvé pour {date_label}"
                }
            
            # Format events
            formatted_events = []
            for event in events:
                start = event['start'].get('dateTime', event['start'].get('date'))
                end = event['end'].get('dateTime', event['end'].get('date'))
                formatted_events.append({
                    'id': event.get('id'),
                    'title': event.get('summary', 'Untitled'),
                    'start': start,
                    'end': end,
                    'description': event.get('description', '')
                })
            
            logger.info(f"Retrieved {len(events)} events")
            return {
                'success': True,
                'events': formatted_events,
                'message': f"✅ {len(events)} événement(s) trouvé(s)"
            }
        
        except Exception as e:
            logger.error(f"Error listing events: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def delete_event_from_token(self, event_title, date_str=None, token=None):
        """Delete event(s) by title and optional date. If title is 'toutes' or 'all', delete ALL events on that date"""
        try:
            if not token:
                raise ValueError("No token provided")
            
            # Create credentials from token data
            credentials = Credentials(
                token=token.get('token'),
                refresh_token=token.get('refresh_token'),
                token_uri=token.get('token_uri'),
                client_id=token.get('client_id'),
                client_secret=token.get('client_secret'),
                scopes=token.get('scopes', SCOPES)
            )
            
            # Build service
            service = self.build_service(credentials)
            
            # Parse date
            tz = pytz.timezone('Europe/Paris')
            today = datetime.now(tz).date()
            
            if date_str and date_str.lower() == 'demain':
                target_date = today + timedelta(days=1)
                start_of_day = tz.localize(datetime.combine(target_date, datetime.min.time()))
                end_of_day = tz.localize(datetime.combine(target_date, datetime.max.time()))
            else:
                start_of_day = tz.localize(datetime.combine(today, datetime.min.time()))
                end_of_day = tz.localize(datetime.combine(today + timedelta(days=7), datetime.max.time()))
            
            # List events to find matching one(s)
            events_result = service.events().list(
                calendarId='primary',
                timeMin=start_of_day.isoformat(),
                timeMax=end_of_day.isoformat(),
                singleEvents=True,
                orderBy='startTime'
            ).execute()
            
            events = events_result.get('items', [])
            deleted_count = 0
            deleted_titles = []
            
            # Check if user wants to delete ALL events on this date
            is_delete_all = event_title.lower() in ['toutes', 'all', 'tous']
            
            # Find and delete matching events
            for event in events:
                should_delete = False
                
                if is_delete_all:
                    # Delete all events on this date
                    should_delete = True
                else:
                    # Delete only events matching the title
                    if event_title.lower() in event.get('summary', '').lower():
                        should_delete = True
                
                if should_delete:
                    event_id = event.get('id')
                    event_summary = event.get('summary', 'Événement')
                    
                    service.events().delete(
                        calendarId='primary',
                        eventId=event_id
                    ).execute()
                    
                    logger.info(f"Event deleted: {event_id} - {event_summary}")
                    deleted_count += 1
                    deleted_titles.append(event_summary)
            
            if deleted_count > 0:
                if deleted_count == 1:
                    message = f"✅ Événement '{deleted_titles[0]}' supprimé"
                else:
                    message = f"✅ {deleted_count} événements supprimés ({', '.join(deleted_titles[:3])}{'...' if deleted_count > 3 else ''})"
                
                return {
                    'success': True,
                    'count': deleted_count,
                    'message': message
                }
            else:
                return {
                    'success': False,
                    'message': f"❌ Aucun événement trouvé pour '{event_title}'"
                }
        
        except Exception as e:
            logger.error(f"Error deleting event: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
