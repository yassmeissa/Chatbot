import re
import string
import unicodedata
from datetime import datetime, timedelta
import pytz
from app.logger import setup_logger

logger = setup_logger(__name__)

# Try to import NLTK for better NLP
try:
    import nltk
    from nltk.tokenize import word_tokenize
    from nltk.corpus import stopwords
    from nltk.stem.snowball import FrenchStemmer
    
    # Download required NLTK data
    try:
        nltk.data.find('tokenizers/punkt')
    except LookupError:
        nltk.download('punkt', quiet=True)
    
    try:
        nltk.data.find('corpora/stopwords')
    except LookupError:
        nltk.download('stopwords', quiet=True)
    
    NLTK_AVAILABLE = True
    stemmer = FrenchStemmer()
    fr_stopwords = set(stopwords.words('french'))
    logger.info("NLTK NLP module loaded successfully")
except ImportError:
    NLTK_AVAILABLE = False
    logger.warning("NLTK not available, using regex-based NLP")


def normalize_accents(text):
    """Remove accents from French text for better matching"""
    if not isinstance(text, str):
        return text
    # Decompose accented characters
    nfd = unicodedata.normalize('NFD', text)
    # Remove accent marks
    return ''.join(c for c in nfd if unicodedata.category(c) != 'Mn')


class MeetingChatbot:
    """Advanced Chatbot for managing meetings and seminars with NLP"""
    
    # Intent patterns with weights and synonyms - nested structure for advanced NLP
    INTENTS = {
        'create': {
            'patterns': [
                r'(crée|créer|nouveau|organiser|plan|schedule|create|add|ajouter|proposer|setup|conf)',
            ],
            'object_patterns': [
                r'(réunion|meeting|séminaire|seminar|événement|event|atelier|workshop)',
            ],
            'weight': 1.0,
            'synonyms': ['créer', 'organiser', 'programmer', 'planifier']
        },
        'cancel': {
            'patterns': [
                r'(annul|cancel|delete|supprimer|remove|déprogrammer|retirer)',
            ],
            'object_patterns': [
                r'(réunion|meeting|séminaire|seminar|événement|event)',
            ],
            'weight': 1.0,
            'synonyms': ['annuler', 'supprimer', 'effacer', 'retirer']
        },
        'update': {
            'patterns': [
                r'(modif|update|change|modifier|reschedule|changer|reporter)',
            ],
            'object_patterns': [
                r'(réunion|meeting|séminaire|seminar|événement|event)',
            ],
            'weight': 0.9,
            'synonyms': ['modifier', 'changer', 'reporter', 'reprogrammer']
        },
        'list': {
            'patterns': [
                r'(list|afficher|show|voir|quels sont|what are|mes|my|dis-moi|donne-moi)',
            ],
            'object_patterns': [
                r'(réunion|meeting|séminaire|seminar|événement|event|agenda|calendrier|agenda)',
            ],
            'weight': 0.95,
            'synonyms': ['lister', 'afficher', 'montrer', 'énumérer']
        },
        'conflicts': {
            'patterns': [
                r'(conflit|conflict|disponib|available|libre|busy|occupé|chevauch)',
            ],
            'object_patterns': [
                r'(conflit|conflict|collision|problème|souci|chevauchement)',
            ],
            'weight': 0.9,
            'synonyms': ['conflit', 'collision', 'chevauchement', 'conflit horaire']
        },
        'help': {
            'patterns': [
                r'^\s*(aide|help|fonctionnement|doc|documentation|quoi faire|what can|comment utiliser)',
            ],
            'object_patterns': [],
            'weight': 1.0,
            'synonyms': ['aide', 'assistance', 'tutorial']
        },
    }
    
    def __init__(self):
        self.entities = {}
        self.confidence_threshold = 0.3
    
    def tokenize_and_clean(self, message):
        """Tokenize and clean message using NLTK if available, else regex"""
        message_lower = message.lower()
        
        if NLTK_AVAILABLE:
            try:
                tokens = word_tokenize(message_lower)
                # Remove stopwords and punctuation, apply stemming
                cleaned_tokens = [
                    stemmer.stem(token) 
                    for token in tokens 
                    if token not in fr_stopwords and token not in string.punctuation
                ]
                return cleaned_tokens
            except Exception as e:
                logger.warning(f"NLTK tokenization failed, falling back to regex: {e}")
        
        # Fallback to regex-based tokenization
        tokens = re.findall(r'\b\w+\b', message_lower)
        return [token for token in tokens if len(token) > 2]
    
    def extract_intent(self, message):
        """Extract intent from user message with confidence scoring"""
        message_lower = message.lower()
        # Normalize accents for better pattern matching
        message_normalized = normalize_accents(message_lower)
        
        intent_scores = {}
        
        # Get cleaned tokens for advanced matching
        cleaned_tokens = self.tokenize_and_clean(message) if NLTK_AVAILABLE else []
        
        for intent, intent_config in self.INTENTS.items():
            score = 0.0
            base_weight = intent_config['weight']
            
            # Check primary patterns (both original and normalized)
            for pattern in intent_config['patterns']:
                # Try with original message
                if re.search(pattern, message_lower):
                    score += base_weight * 0.6
                # Try with normalized message (no accents)
                else:
                    normalized_pattern = normalize_accents(pattern)
                    if re.search(normalized_pattern, message_normalized):
                        score += base_weight * 0.6
            
            # Check object patterns (both original and normalized)
            for obj_pattern in intent_config['object_patterns']:
                # Try with original message
                if re.search(obj_pattern, message_lower):
                    score += base_weight * 0.4
                # Try with normalized message (no accents)
                else:
                    normalized_pattern = normalize_accents(obj_pattern)
                    if re.search(normalized_pattern, message_normalized):
                        score += base_weight * 0.4
            
            # Check for synonyms (bonus points)
            if cleaned_tokens:
                for synonym in intent_config['synonyms']:
                    if synonym in cleaned_tokens:
                        score += 0.1
            
            intent_scores[intent] = score
        
        # Get best intent with confidence
        if intent_scores:
            best_intent = max(intent_scores, key=intent_scores.get)
            confidence = intent_scores[best_intent]
            
            if confidence >= self.confidence_threshold:
                logger.info(f"Intent detected: {best_intent} (confidence: {confidence:.2f})")
                return best_intent
        
        logger.info("No intent detected with sufficient confidence")
        return 'unknown'
    
    def extract_entities(self, message):
        """Extract entities from user message with advanced NLP"""
        entities = {
            'title': None,
            'date': None,
            'start_time': None,
            'end_time': None,
            'attendees': [],
            'description': None,
            'confidence_scores': {}
        }
        
        # Extract email addresses (attendees)
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        entities['attendees'] = re.findall(email_pattern, message)
        
        # Enhanced date extraction with multiple patterns
        date_patterns = [
            (r'\bdemain\b', 'tomorrow'),
            (r"\baujour[d'h]?ui\b", 'today'),
            (r'\b(lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche)\b', 'day_name'),
            (r'(\d{1,2})[/-](\d{1,2})(?:[/-](\d{2,4}))?', 'numeric'),
            (r'dans\s+(\d+)\s+(jour|jours|day|days)', 'relative'),
        ]
        
        for pattern, pattern_type in date_patterns:
            match = re.search(pattern, message, re.IGNORECASE)
            if match:
                entities['date'] = match.group(0)
                entities['confidence_scores']['date'] = 0.95
                break
        
        # Enhanced time extraction with multiple formats
        time_patterns = [
            (r'(\d{1,2}):(\d{2})\s*(?:h|:)?(?:\s*(?:AM|PM|am|pm))?', 'hm_format'),  # 14:30 or 14h30
            (r'(\d{1,2})\s*h(?:eure)?s?(?:\s*et\s*(\d{2})\s*min)?', 'h_format'),  # 14h ou 14h30min
            (r'(\d{1,2})\s*h\s*(\d{2})', 'h_space_format'),  # 14 h 30
            (r'midi|13\s*h', 'noon'),
            (r'minuit|00\s*h', 'midnight'),
        ]
        
        times_found = []
        for pattern, pattern_type in time_patterns:
            matches = re.finditer(pattern, message, re.IGNORECASE)
            for match in matches:
                times_found.append(match.group(0))
        
        if len(times_found) >= 1:
            entities['start_time'] = times_found[0]
            entities['confidence_scores']['start_time'] = 0.90
        if len(times_found) >= 2:
            entities['end_time'] = times_found[1]
            entities['confidence_scores']['end_time'] = 0.90
        
        # Extract title/subject from message (words between verb and date/time)
        title_keywords = r'(?:crée|create|réunion|meeting|séminaire|seminar|event|événement|appel|call|discussion|atelier|workshop)\s+([^,]*?)(?:demain|aujourd|lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche|\d|$)'
        title_match = re.search(title_keywords, message, re.IGNORECASE)
        if title_match:
            title = title_match.group(1).strip()
            if len(title) > 3:  # Only if meaningful
                entities['title'] = title
                entities['confidence_scores']['title'] = 0.8
        
        logger.info(f"Entities extracted: {entities}")
        return entities
    
    def parse_datetime(self, date_str, time_str=None, tz=None):
        """Parse date and time strings to datetime object with advanced handling"""
        if tz is None:
            tz = pytz.UTC
        
        try:
            # Handle relative dates
            today = datetime.now(tz).date()
            date_str_lower = date_str.lower() if date_str else ''
            
            if date_str_lower in ['demain', 'tomorrow']:
                date_obj = today + timedelta(days=1)
            elif date_str_lower in ['aujourd\'hui', 'today', 'aujourd hui']:
                date_obj = today
            elif date_str_lower in ['dans 1 jour', 'in 1 day']:
                date_obj = today + timedelta(days=1)
            else:
                # Try to parse as date with multiple formats
                date_formats = [
                    '%d/%m/%Y', '%d-%m-%Y', '%Y-%m-%d', '%Y/%m/%d',
                    '%d/%m/%y', '%d-%m-%y',
                    '%d.%m.%Y', '%d.%m.%y',
                ]
                
                date_obj = None
                for fmt in date_formats:
                    try:
                        date_obj = datetime.strptime(date_str, fmt).date()
                        break
                    except ValueError:
                        continue
                
                if date_obj is None:
                    logger.warning(f"Could not parse date: {date_str}")
                    return None
            
            # Combine with time if provided
            if time_str:
                time_str_clean = time_str.replace('h', ':').replace('midi', '13:00').replace('minuit', '00:00')
                
                time_formats = [
                    '%H:%M', '%H:%M %p', '%H:%M%p', '%I:%M %p',
                    '%H:%M:%S', '%H:%M:%S %p'
                ]
                
                time_obj = None
                for fmt in time_formats:
                    try:
                        time_obj = datetime.strptime(time_str_clean, fmt).time()
                        break
                    except ValueError:
                        continue
                
                if time_obj:
                    dt = datetime.combine(date_obj, time_obj)
                    return tz.localize(dt)
            
            # Return date at midnight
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
