import pytest
from app.chatbot import MeetingChatbot
from datetime import datetime, timedelta
import pytz


class TestMeetingChatbot:
    """Test MeetingChatbot class"""
    
    @pytest.fixture
    def chatbot(self):
        return MeetingChatbot()
    
    def test_extract_intent_create(self, chatbot):
        """Test intent extraction for create"""
        message = "Crée une réunion demain"
        intent = chatbot.extract_intent(message)
        assert intent == 'create'
    
    def test_extract_intent_cancel(self, chatbot):
        """Test intent extraction for cancel"""
        message = "Annule la réunion"
        intent = chatbot.extract_intent(message)
        assert intent == 'cancel'
    
    def test_extract_intent_list(self, chatbot):
        """Test intent extraction for list"""
        message = "Montre moi mes réunions"
        intent = chatbot.extract_intent(message)
        assert intent == 'list'
    
    def test_extract_intent_unknown(self, chatbot):
        """Test intent extraction for unknown"""
        message = "Bonjour comment allez vous?"
        intent = chatbot.extract_intent(message)
        assert intent == 'unknown'
    
    def test_extract_entities_emails(self, chatbot):
        """Test entity extraction for emails"""
        message = "Inviter john@example.com et marie@example.com"
        entities = chatbot.extract_entities(message)
        assert len(entities['attendees']) == 2
        assert 'john@example.com' in entities['attendees']
        assert 'marie@example.com' in entities['attendees']
    
    def test_extract_entities_dates(self, chatbot):
        """Test entity extraction for dates"""
        message = "Réunion demain à 14:30"
        entities = chatbot.extract_entities(message)
        assert entities['date'] == 'demain'
        assert entities['start_time'] == '14:30'
    
    def test_parse_datetime_tomorrow(self, chatbot):
        """Test datetime parsing for tomorrow"""
        tz = pytz.UTC
        dt = chatbot.parse_datetime('demain', '14:30', tz)
        assert dt is not None
        assert dt.hour == 14
        assert dt.minute == 30
    
    def test_parse_datetime_today(self, chatbot):
        """Test datetime parsing for today"""
        tz = pytz.UTC
        dt = chatbot.parse_datetime('aujourd\'hui', '10:00', tz)
        assert dt is not None
        assert dt.hour == 10
    
    def test_generate_response_create(self, chatbot):
        """Test response generation for create"""
        response = chatbot.generate_response('create', data={'title': 'Test Meeting'})
        assert 'réunion' in response.lower()
    
    def test_generate_response_help(self, chatbot):
        """Test response generation for help"""
        response = chatbot.generate_response('help')
        assert 'aide' in response.lower() or 'help' in response.lower()
    
    def test_process_message(self, chatbot):
        """Test message processing"""
        result = chatbot.process_message("Crée une réunion demain")
        assert 'intent' in result
        assert 'entities' in result
        assert 'message' in result
        assert result['intent'] == 'create'
