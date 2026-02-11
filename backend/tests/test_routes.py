import pytest
from flask import session


class TestAuthRoutes:
    """Test authentication routes"""
    
    def test_auth_status_unauthenticated(self, client):
        """Test auth status when not authenticated"""
        response = client.get('/api/auth/status')
        assert response.status_code == 200
        data = response.get_json()
        assert data['authenticated'] is False
    
    def test_logout(self, client):
        """Test logout endpoint"""
        response = client.post('/api/auth/logout')
        assert response.status_code == 200
        data = response.get_json()
        assert 'message' in data


class TestMeetingRoutes:
    """Test meeting routes"""
    
    def test_get_meetings_unauthenticated(self, client):
        """Test get meetings without authentication"""
        response = client.get('/api/meetings')
        assert response.status_code == 401
    
    def test_create_meeting_unauthenticated(self, client):
        """Test create meeting without authentication"""
        response = client.post('/api/meetings', json={
            'title': 'Test Meeting',
            'start_time': '2025-02-12T14:00:00',
            'end_time': '2025-02-12T15:00:00'
        })
        assert response.status_code == 401
    
    def test_create_meeting_missing_fields(self, client):
        """Test create meeting with missing fields"""
        with client:
            with client.session_transaction() as sess:
                sess['user_authenticated'] = True
            
            response = client.post('/api/meetings', json={
                'title': 'Test Meeting'
            })
            # Should fail due to missing dates
            assert response.status_code in [400, 401]


class TestChatbotRoutes:
    """Test chatbot routes"""
    
    def test_get_help(self, client):
        """Test get help endpoint"""
        response = client.get('/api/chatbot/help')
        assert response.status_code == 200
        data = response.get_json()
        assert 'help' in data
    
    def test_process_message_unauthenticated(self, client):
        """Test process message without authentication"""
        response = client.post('/api/chatbot/message', json={
            'message': 'Crée une réunion'
        })
        assert response.status_code == 401
    
    def test_process_message_missing_field(self, client):
        """Test process message with missing field"""
        with client:
            with client.session_transaction() as sess:
                sess['user_authenticated'] = True
            
            response = client.post('/api/chatbot/message', json={})
            assert response.status_code == 400
