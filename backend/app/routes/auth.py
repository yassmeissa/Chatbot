from flask import request, session, redirect, jsonify
from app.routes import auth_bp
from app.google_calendar import GoogleCalendarManager
from app.logger import setup_logger

logger = setup_logger(__name__)


@auth_bp.route('/login', methods=['GET'])
def login():
    """Initiate OAuth2 login flow"""
    try:
        manager = GoogleCalendarManager()
        auth_url, state = manager.get_auth_url()
        
        # Store state in session for verification
        session['oauth_state'] = state
        
        logger.info("Login initiated")
        return jsonify({'auth_url': auth_url}), 200
    
    except Exception as e:
        logger.error(f"Login error: {str(e)}")
        return jsonify({'error': str(e)}), 500


@auth_bp.route('/callback', methods=['GET'])
def callback():
    """OAuth2 callback endpoint"""
    try:
        code = request.args.get('code')
        state = request.args.get('state')
        error = request.args.get('error')
        
        if error:
            logger.error(f"OAuth error: {error}")
            return jsonify({'error': error}), 400
        
        if not code:
            logger.error("No authorization code provided")
            return jsonify({'error': 'No authorization code provided'}), 400
        
        # Verify state
        if state != session.get('oauth_state'):
            logger.error("Invalid OAuth state")
            return jsonify({'error': 'Invalid state parameter'}), 400
        
        # Exchange code for token
        manager = GoogleCalendarManager()
        token_data = manager.exchange_code_for_token(code, state)
        
        # Store token in session
        session['google_token'] = token_data
        session['user_authenticated'] = True
        
        logger.info("User authenticated successfully")
        return redirect(f"{request.environ.get('HTTP_ORIGIN', 'http://localhost:3000')}/dashboard")
    
    except Exception as e:
        logger.error(f"Callback error: {str(e)}")
        return jsonify({'error': str(e)}), 500


@auth_bp.route('/logout', methods=['POST'])
def logout():
    """Logout user"""
    try:
        session.clear()
        logger.info("User logged out")
        return jsonify({'message': 'Logged out successfully'}), 200
    
    except Exception as e:
        logger.error(f"Logout error: {str(e)}")
        return jsonify({'error': str(e)}), 500


@auth_bp.route('/status', methods=['GET'])
def auth_status():
    """Check authentication status"""
    is_authenticated = session.get('user_authenticated', False)
    return jsonify({'authenticated': is_authenticated}), 200
