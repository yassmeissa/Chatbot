#!/usr/bin/env python3
"""
Simple Flask server for Chatbot
Simplified version that bypasses port conflicts
"""
import os
import sys
import socket
from flask import Flask, request, jsonify
from flask_cors import CORS

# Add backend to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.chatbot import MeetingChatbot
from app.logger import setup_logger

logger = setup_logger(__name__)

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Initialize chatbot
chatbot = MeetingChatbot()

# Find an available port
def find_available_port(start_port=3000, max_attempts=100):
    """Find an available port"""
    for port in range(start_port, start_port + max_attempts):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.bind(('127.0.0.1', port))
            s.close()
            return port
        except OSError:
            continue
    return None

# Routes
@app.route('/api/chatbot/test', methods=['POST'])
def test_chatbot():
    """Test chatbot endpoint - no auth required"""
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

@app.route('/api/chatbot/help', methods=['GET'])
def get_help():
    """Get chatbot help"""
    try:
        help_text = chatbot.generate_response('help')
        return jsonify({'help': help_text}), 200
    except Exception as e:
        logger.error(f"Error getting help: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/auth/status', methods=['GET'])
def auth_status():
    """Get auth status"""
    return jsonify({'authenticated': False}), 200

@app.route('/health', methods=['GET'])
def health():
    """Health check"""
    return jsonify({'status': 'ok'}), 200

if __name__ == '__main__':
    # Find available port
    port = find_available_port(start_port=5000)
    
    if port is None:
        print("❌ Could not find available port!")
        sys.exit(1)
    
    print("\n" + "="*70)
    print("🤖 CHATBOT DE GESTION DES RÉUNIONS")
    print("="*70)
    print(f"✅ Serveur lancé sur http://localhost:{port}")
    print(f"📱 Interface: file:///Users/yassmeissa/ProjetChatbot/backend/test_chatbot.html")
    print(f"🔗 API: http://localhost:{port}/api/chatbot/test")
    print("="*70 + "\n")
    
    # Update the HTML file with correct port
    html_file = '/Users/yassmeissa/ProjetChatbot/backend/test_chatbot.html'
    if os.path.exists(html_file):
        with open(html_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace port in HTML
        import re
        content = re.sub(
            r"const API_URL = 'http://localhost:\d+/api/chatbot/test'",
            f"const API_URL = 'http://localhost:{port}/api/chatbot/test'",
            content
        )
        
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(content)
        
        logger.info(f"Updated HTML with port {port}")
    
    # Run server
    app.run(host='127.0.0.1', port=port, debug=False)
