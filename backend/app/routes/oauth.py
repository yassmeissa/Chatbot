from flask import Blueprint, redirect, request, jsonify, session
from google_auth_oauthlib.flow import Flow
import os
import json
from app.logger import setup_logger

logger = setup_logger(__name__)

oauth_bp = Blueprint('oauth', __name__, url_prefix='/oauth')

SCOPES = ['https://www.googleapis.com/auth/calendar']

@oauth_bp.route('/authorize', methods=['GET'])
def authorize():
    """Generate Google OAuth authorization URL"""
    try:
        client_id = os.environ.get('GOOGLE_CLIENT_ID')
        client_secret = os.environ.get('GOOGLE_CLIENT_SECRET')
        redirect_uri = os.environ.get('GOOGLE_REDIRECT_URI')
        
        if not all([client_id, client_secret, redirect_uri]):
            return jsonify({'error': 'OAuth credentials not configured'}), 500
        
        # Create OAuth flow
        client_config = {
            "installed": {
                "client_id": client_id,
                "client_secret": client_secret,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "redirect_uris": [redirect_uri]
            }
        }
        
        flow = Flow.from_client_config(
            client_config,
            scopes=SCOPES,
            redirect_uri=redirect_uri
        )
        
        auth_url, state = flow.authorization_url(
            access_type='offline',
            include_granted_scopes='true',
            prompt='consent'
        )
        
        # Store state in session
        session['oauth_state'] = state
        
        logger.info(f"Authorization URL generated")
        return redirect(auth_url)
    
    except Exception as e:
        logger.error(f"Error during authorization: {str(e)}")
        return jsonify({'error': str(e)}), 500

@oauth_bp.route('/callback', methods=['GET'])
def callback():
    """Handle OAuth callback"""
    try:
        code = request.args.get('code')
        state = request.args.get('state')
        
        if not code:
            error = request.args.get('error', 'Unknown error')
            logger.error(f"OAuth error: {error}")
            return jsonify({'error': error}), 400
        
        client_id = os.environ.get('GOOGLE_CLIENT_ID')
        client_secret = os.environ.get('GOOGLE_CLIENT_SECRET')
        redirect_uri = os.environ.get('GOOGLE_REDIRECT_URI')
        
        client_config = {
            "installed": {
                "client_id": client_id,
                "client_secret": client_secret,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "redirect_uris": [redirect_uri]
            }
        }
        
        flow = Flow.from_client_config(
            client_config,
            scopes=SCOPES,
            redirect_uri=redirect_uri,
            state=state
        )
        
        # Exchange code for token
        flow.fetch_token(code=code)
        credentials = flow.credentials
        
        # Save token to a JSON file (more reliable than .env)
        token_data = {
            'token': credentials.token,
            'refresh_token': credentials.refresh_token,
            'token_uri': credentials.token_uri,
            'client_id': credentials.client_id,
            'client_secret': credentials.client_secret,
            'scopes': credentials.scopes
        }
        
        # Save to token.json file
        token_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'token.json')
        
        with open(token_path, 'w') as f:
            json.dump(token_data, f, indent=2)
        
        logger.info("OAuth token saved to token.json")
        
        # Redirect to chatbot interface
        return redirect('http://localhost:3333/chatbot_calendar.html?authorized=true')
    
    except Exception as e:
        logger.error(f"Error during OAuth callback: {str(e)}")
        return f'''
        <html>
            <head><title>Erreur d'autorisation</title></head>
            <body style="font-family: Arial; text-align: center; padding: 50px;">
                <h1>❌ Erreur d'autorisation</h1>
                <p>{str(e)}</p>
            </body>
        </html>
        '''
