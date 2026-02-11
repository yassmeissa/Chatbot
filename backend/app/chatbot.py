import re
from datetime import datetime, timedelta
import pytz
from app.logger import setup_logger

logger = setup_logger(__name__)


class MeetingChatbot:
    """Chatbot for managing meetings and seminars"""
    
    # Intent patterns - ordered by specificity (more specific patterns first)
    INTENTS = {
        'cancel': r'(annul|cancel|delete|supprimer|remove)',
        'update': r'(modif|update|change|modifier|reschedule)',
        'list': r'(list|afficher|show|voir|quels sont|what are|mes|my)',
        'conflicts': r'(conflit|conflict|disponib|available|libre|busy|occupé)',
        'create': r'(crée|créer|nouveau|organiser|plan|schedule|create|add|ajouter)',
        'help': r'^\s*(aide|help|fonctionnement|doc|documentation|quoi faire|what can|comment utiliser)\s*[?!]?$',
    }
    
    def __init__(self):
        self.entities = {}
    
    def extract_intent(self, message):
        """Extract intent from user message"""
        message_lower = message.lower()
        
        for intent, pattern in self.INTENTS.items():
            if re.search(pattern, message_lower):
                logger.info(f"Intent detected: {intent}")
                return intent
        
        return 'unknown'
    
    def extract_entities(self, message):
        """Extract entities from user message"""
        entities = {
            'title': None,
            'date': None,
            'start_time': None,
            'end_time': None,
            'attendees': [],
            'description': None
        }
        
        # Extract email addresses (attendees)
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        entities['attendees'] = re.findall(email_pattern, message)
        
        # Extract dates (simple patterns like "demain", "tomorrow", "23/01/2025", "2025-01-23")
        date_pattern = r'(\d{1,2}[/-]\d{1,2}[/-]\d{4}|\d{4}[/-]\d{1,2}[/-]\d{1,2}|demain|tomorrow|aujourd\'hui|today|lundi|monday|mardi|tuesday|mercredi|wednesday|jeudi|thursday|vendredi|friday|samedi|saturday|dimanche|sunday)'
        dates = re.findall(date_pattern, message, re.IGNORECASE)
        if dates:
            entities['date'] = dates[0]
        
        # Extract times (simple patterns like "14:30", "2:30 PM", "14h30")
        time_pattern = r'(\d{1,2}[h:]\d{2}(?:\s?(?:AM|PM|am|pm))?)'
        times = re.findall(time_pattern, message)
        if len(times) >= 1:
            entities['start_time'] = times[0]
        if len(times) >= 2:
            entities['end_time'] = times[1]
        
        logger.info(f"Entities extracted: {entities}")
        return entities
    
    def parse_datetime(self, date_str, time_str=None, tz=None):
        """Parse date and time strings to datetime object"""
        if tz is None:
            tz = pytz.UTC
        
        try:
            # Handle relative dates
            today = datetime.now(tz).date()
            
            if date_str.lower() in ['demain', 'tomorrow']:
                date_obj = today + timedelta(days=1)
            elif date_str.lower() in ['aujourd\'hui', 'today']:
                date_obj = today
            else:
                # Try to parse as date
                for fmt in ['%d/%m/%Y', '%d-%m-%Y', '%Y-%m-%d', '%Y/%m/%d']:
                    try:
                        date_obj = datetime.strptime(date_str, fmt).date()
                        break
                    except ValueError:
                        continue
                else:
                    return None
            
            # Combine with time
            if time_str:
                for fmt in ['%H:%M', '%H:%M %p', '%H:%M%p', '%I:%M %p']:
                    try:
                        time_obj = datetime.strptime(time_str.replace('h', ':'), fmt).time()
                        dt = datetime.combine(date_obj, time_obj)
                        return tz.localize(dt)
                    except ValueError:
                        continue
            
            return tz.localize(datetime.combine(date_obj, datetime.min.time()))
        
        except Exception as e:
            logger.error(f"Error parsing datetime: {str(e)}")
            return None
    
    def generate_response(self, intent, entities=None, data=None):
        """Generate chatbot response based on intent"""
        responses = {
            'create': "Je vais créer une réunion avec les détails suivants:\n{details}",
            'cancel': "La réunion a été annulée avec succès.",
            'update': "La réunion a été mise à jour.",
            'list': "Voici vos réunions à venir:\n{events}",
            'conflicts': "Voici les conflits détectés:\n{conflicts}",
            'help': """Voici l'aide - je suis un chatbot de gestion des réunions. Voici ce que je peux faire:
- Créer une réunion: "Crée une réunion demain à 14:30"
- Annuler une réunion: "Annule la réunion de 14:30"
- Modifier une réunion: "Modifie la réunion de 14:30 à 15:00"
- Lister les réunions: "Montre moi mes réunions"
- Vérifier les conflits: "Y a-t-il des conflits demain?"
""",
            'unknown': "Je n'ai pas compris votre demande. Tapez 'aide' pour voir les commandes disponibles."
        }
        
        response = responses.get(intent, responses['unknown'])
        
        if data and isinstance(data, dict):
            if 'details' in data and '{details}' in response:
                details = '\n'.join([f"- {k}: {v}" for k, v in data.items() if v])
                response = response.format(details=details)
            elif 'events' in data and '{events}' in response:
                events = '\n'.join([f"- {event}" for event in data['events']])
                response = response.format(events=events if events else "Aucune réunion trouvée")
            elif 'conflicts' in data and '{conflicts}' in response:
                conflicts = '\n'.join([f"- {conf}" for conf in data['conflicts']])
                response = response.format(conflicts=conflicts if conflicts else "Aucun conflit détecté")
        
        logger.info(f"Response generated for intent '{intent}'")
        return response
    
    def process_message(self, message):
        """Process user message and return response"""
        intent = self.extract_intent(message)
        entities = self.extract_entities(message)
        
        return {
            'intent': intent,
            'entities': entities,
            'message': self.generate_response(intent)
        }
