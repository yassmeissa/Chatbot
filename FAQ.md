# ❓ Frequently Asked Questions (FAQ)

## Getting Started

### Q: How do I start the project?
A: Follow these 3 steps:
```bash
# Terminal 1: Backend
cd backend && python -m venv venv && source venv/bin/activate && pip install -r requirements.txt && cp .env.example .env
# Edit .env with Google credentials, then:
python app.py

# Terminal 2: Frontend
cd frontend && npm install && cp .env.example .env && npm run dev
```
Then open http://localhost:3000

### Q: What are the system requirements?
A: 
- Python 3.9+
- Node.js 16+
- Google account with Calendar API enabled
- ~500MB disk space
- 2GB RAM

### Q: Do I need Google Calendar API credentials?
A: Yes! Follow these steps:
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable Google Calendar API
4. Create OAuth2 Web credentials
5. Download JSON → save as `backend/credentials.json`

### Q: Where do I put the credentials.json file?
A: In the `backend/` directory:
```
ProjetChatbot/
├── backend/
│   ├── credentials.json  ← HERE
│   ├── app.py
│   └── ...
```

## Development

### Q: How do I run tests?
A: 
```bash
cd backend
pytest -v              # All tests
pytest --cov=app tests/  # With coverage
pytest -k test_chatbot   # Specific test
```

### Q: How do I add a new feature to the chatbot?
A:
1. Update `backend/app/chatbot.py` with new intent pattern
2. Add test in `backend/tests/test_chatbot.py`
3. Update `MeetingChatbot.generate_response()` with new response
4. Test with `pytest`

### Q: How do I add a new API endpoint?
A:
1. Create handler in `backend/app/routes/module.py`
2. Register in `backend/app/routes/__init__.py`
3. Add tests in `backend/tests/test_routes.py`
4. Document in README.md

### Q: How do I add a new React component?
A:
1. Create file in `frontend/src/components/ComponentName.jsx`
2. Export the component
3. Import in the page that uses it
4. Style with Tailwind classes

### Q: What's the difference between requirements.txt and requirements-dev.txt?
A:
- `requirements.txt`: Production dependencies (Flask, Google API, etc.)
- `requirements-dev.txt`: Development tools (pytest, black, linter, etc.)
- Install dev: `pip install -r requirements-dev.txt`

### Q: How do I format my code?
A:
```bash
cd backend
black app/          # Format Python
isort app/          # Sort imports
flake8 app/         # Check lint
```

## Troubleshooting

### Q: I get "Module not found" errors
A: Make sure you're in the virtual environment:
```bash
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
```

### Q: I get CORS errors
A: Update your backend `.env`:
```
FRONTEND_URL=http://localhost:3000
```
Make sure Flask is restarted after changing `.env`

### Q: Google Calendar API returns 401 error
A: Check:
1. `credentials.json` exists in backend folder
2. API is enabled in Google Cloud Console
3. Your token hasn't expired (refresh it)

### Q: Port 5000 or 3000 is already in use
A: Kill the process:
```bash
# macOS/Linux
lsof -ti:5000 | xargs kill  # For port 5000
lsof -ti:3000 | xargs kill  # For port 3000

# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

Or change the port in the app (see .env or config.py)

### Q: The chatbot doesn't recognize my command
A: 
- Check the spelling and language (French or English)
- Try simpler phrasing
- Check logs: `tail -f backend/logs/chatbot_*.log`
- Update regex patterns in `backend/app/chatbot.py`

### Q: Tests are failing
A:
1. Make sure backend is NOT running
2. Use test config: Check `conftest.py`
3. Run with verbose: `pytest -v --tb=short`
4. Check fixture setup in `conftest.py`

### Q: Logs are not being created
A:
1. Check backend/logs directory exists
2. Check file permissions: `chmod 755 backend/logs`
3. Check LOG_LEVEL in `.env`
4. Run backend again to trigger log creation

## Deployment

### Q: How do I deploy to production?
A:
1. Set `FLASK_ENV=production` in `.env`
2. Change `SECRET_KEY` to a strong random string
3. Set `SESSION_COOKIE_SECURE=True`
4. Use Docker: `docker-compose up --build`
5. Setup reverse proxy (nginx)
6. Enable HTTPS

### Q: Can I use this with Heroku?
A:
1. Create `Procfile`: `web: gunicorn app:app`
2. Create `runtime.txt`: `python-3.11.0`
3. Set env vars in Heroku dashboard
4. Deploy with `git push heroku main`

### Q: How do I backup my data?
A:
Since Google Calendar is used as the database:
- All meetings are automatically backed up to Google
- Export calendar from Google Calendar settings (optional)
- Logs are stored in `backend/logs/` (backup regularly)

## Features & Functionality

### Q: How do I create a meeting via the chatbot?
A:
Examples that work:
- "Crée une réunion demain à 14:30"
- "Create a meeting tomorrow at 2:30 PM"
- "Organise un séminaire le 15/02/2025"
- "Schedule meeting with john@example.com and marie@example.com"

### Q: Can I set recurring meetings?
A:
Not yet in the current version. Planned for future release.
Current workaround: Create individual meetings manually.

### Q: How do automated reminders work?
A:
When you create a meeting:
1. 24 hours before: Email reminder (via Google)
2. 30 minutes before: Desktop notification (via Google)
You can modify in Google Calendar settings.

### Q: Can I invite people who don't have Google accounts?
A:
Yes! Google Calendar sends them:
1. Email invitation
2. They can respond with their email
3. No Google account needed

### Q: How do conflicts get detected?
A:
When creating/updating a meeting:
1. System checks your calendar for overlaps
2. If conflict found: returns list of conflicts
3. You can choose to override or reschedule

### Q: What languages are supported?
A:
Currently:
- ✅ French (Français)
- ✅ English
- Coming soon: Spanish, German, Italian

## Performance & Optimization

### Q: Is the app slow?
A:
Check:
1. Backend logs: `tail backend/logs/chatbot_*.log`
2. Network tab in browser DevTools
3. Google Calendar API quota usage
4. Check Python version: `python --version`

### Q: How can I speed it up?
A:
1. Use production mode: `FLASK_ENV=production`
2. Enable caching (future feature)
3. Use Gunicorn with multiple workers
4. Deploy closer to users
5. Optimize database queries

### Q: How many users can the app support?
A:
- Current: ~10-50 concurrent users (local setup)
- Production: Can scale to thousands with:
  - Load balancer
  - Multiple backend instances
  - Database (instead of Google Calendar)
  - Caching layer (Redis)

## Code Quality

### Q: How do I check code quality?
A:
```bash
cd backend
flake8 app/          # Linting
black --check app/   # Format check
pytest --cov=app     # Coverage
```

### Q: What's the test coverage?
A:
Current: ~70%
Run to see: `pytest --cov=app --cov-report=html`
Then open `htmlcov/index.html`

### Q: How do I document my code?
A:
Follow Google style:
```python
def create_event(self, title, start_time, end_time):
    """Create an event on Google Calendar.
    
    Args:
        title (str): Event title
        start_time (datetime): Start time
        end_time (datetime): End time
    
    Returns:
        dict: Created event data
    
    Raises:
        ValueError: If times are invalid
    """
```

## Contributing

### Q: Can I contribute to this project?
A:
Yes! See `CONTRIBUTING.md` for guidelines:
1. Fork the repository
2. Create feature branch
3. Make changes
4. Add tests
5. Submit pull request

### Q: What should I work on?
A:
Check the roadmap in `README.md`:
- Advanced NLP
- Meeting room scheduling
- Slack/Teams integration
- Mobile app
- Analytics dashboard

### Q: How do I report a bug?
A:
Create a GitHub issue with:
1. Detailed description
2. Steps to reproduce
3. Expected vs actual behavior
4. Screenshots/logs
5. Your environment (OS, Python, Node versions)

## Integration

### Q: Can I integrate with Slack?
A:
Not yet. Planned feature:
- Slack bot for meeting commands
- Slack notifications for conflicts
- Slack reminders

### Q: Can I integrate with Teams?
A:
Not yet. Same as Slack, planned for future.

### Q: Can I use my own calendar instead of Google?
A:
Currently only Google Calendar supported.
Future plans for:
- Outlook/Office 365
- iCloud Calendar
- CalDAV (generic)

## Getting Help

### Q: Where's the documentation?
A:
- `README.md` - Main documentation
- `SETUP.md` - Setup instructions
- `ARCHITECTURE.md` - System design
- `CONTRIBUTING.md` - Contributing guide
- `PROJECT_SUMMARY.md` - Project overview
- Code comments - Inline documentation

### Q: I found a bug, who do I contact?
A:
1. Check existing issues on GitHub
2. Open a new GitHub issue
3. Include all relevant information
4. Be patient, we'll help! 😊

### Q: Can I get commercial support?
A:
Currently community-supported.
For enterprise needs, please reach out via email.

### Q: Is there a Slack community?
A:
Not yet! If you'd like to start one, contact us.

### Q: How often is this updated?
A:
Regular updates are planned:
- Bug fixes: As discovered
- Features: Monthly
- Dependencies: Quarterly
- Documentation: As needed

---

**Still have questions?**

Check the documentation files:
- Technical: See `ARCHITECTURE.md`
- Setup: See `SETUP.md`
- Code: See inline comments
- Contributing: See `CONTRIBUTING.md`

Or open an issue on GitHub! 🚀
