# 🎉 Chatbot de Gestion des Réunions et Séminaires - Project Complete

## ✅ Project Summary

A complete full-stack chatbot application for managing meetings and seminars with Google Calendar integration, conflict detection, and automated reminders.

**Period**: 08.2025 – 12.2025  
**Status**: ✅ Complete & Ready for Development

---

## 📦 What's Included

### Backend (Python + Flask)
✅ Complete REST API with Flask  
✅ Google Calendar API integration (OAuth2)  
✅ Intelligent chatbot with NLP capabilities  
✅ Conflict detection system  
✅ Comprehensive logging with rotation  
✅ Unit tests with Pytest  
✅ Production-ready configuration  

### Frontend (React + Tailwind)
✅ Modern React 18 application  
✅ Beautiful UI with Tailwind CSS  
✅ State management with Zustand  
✅ Real-time chatbot interface  
✅ Meeting management dashboard  
✅ Responsive design (mobile-friendly)  

### DevOps & Documentation
✅ Docker & Docker Compose setup  
✅ Comprehensive README with examples  
✅ Setup guide with step-by-step instructions  
✅ Contributing guidelines  
✅ .gitignore for clean repositories  
✅ EditorConfig for consistent formatting  

---

## 📁 Project Structure

```
ProjetChatbot/
│
├── 📄 README.md                 (Complete documentation)
├── 📄 SETUP.md                  (Quick start guide)
├── 📄 CONTRIBUTING.md           (Development guidelines)
├── 🔧 docker-compose.yml        (Docker orchestration)
├── ⚙️ .editorconfig             (Code formatting)
├── 📝 .gitignore                (Git configuration)
│
├── 🔧 backend/                  (Python + Flask)
│   ├── app.py                   (Application entry point)
│   ├── app/
│   │   ├── __init__.py          (Factory pattern)
│   │   ├── config.py            (Dev/Prod/Test configs)
│   │   ├── logger.py            (Logging setup)
│   │   ├── chatbot.py           (Chatbot logic & NLP)
│   │   ├── google_calendar.py   (Google Calendar API)
│   │   └── routes/
│   │       ├── __init__.py      (Blueprint registration)
│   │       ├── auth.py          (OAuth2 authentication)
│   │       ├── meeting.py       (Meeting CRUD operations)
│   │       └── chatbot.py       (Chatbot endpoints)
│   ├── tests/
│   │   ├── conftest.py          (Pytest fixtures)
│   │   ├── test_chatbot.py      (Chatbot tests)
│   │   └── test_routes.py       (Route tests)
│   ├── requirements.txt         (Dependencies)
│   ├── requirements-dev.txt     (Dev dependencies)
│   ├── .env.example             (Environment template)
│   └── Dockerfile               (Backend container)
│
├── 🎨 frontend/                 (React + Vite)
│   ├── index.html               (HTML entry point)
│   ├── package.json             (Dependencies)
│   ├── vite.config.js           (Build configuration)
│   ├── tailwind.config.js       (Tailwind theme)
│   ├── postcss.config.js        (CSS processing)
│   ├── .env.example             (Environment template)
│   ├── Dockerfile               (Frontend container)
│   ├── src/
│   │   ├── main.jsx             (React entry)
│   │   ├── App.jsx              (Main app component)
│   │   ├── index.css            (Global styles)
│   │   ├── store.js             (Zustand state)
│   │   ├── components/
│   │   │   ├── Navbar.jsx       (Navigation)
│   │   │   ├── ChatbotInterface.jsx  (Chat UI)
│   │   │   ├── MeetingCard.jsx  (Display component)
│   │   │   └── MeetingForm.jsx  (Form component)
│   │   ├── pages/
│   │   │   ├── LoginPage.jsx    (Authentication)
│   │   │   ├── DashboardPage.jsx (Dashboard)
│   │   │   ├── ChatbotPage.jsx  (Chat page)
│   │   │   └── MeetingsPage.jsx (Meetings list)
│   │   └── services/
│   │       ├── api.js           (Axios instance)
│   │       └── chatbot.js       (Chatbot service)
│   └── public/                  (Static assets)
```

---

## 🚀 Quick Start

### 1️⃣ Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with Google Calendar credentials
python app.py
```

### 2️⃣ Frontend Setup
```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

### 3️⃣ Access Application
- Frontend: http://localhost:3000
- Backend API: http://localhost:5000/api

---

## 🎯 Key Features

### 1. Chatbot Intelligence
- **Intent Recognition**: Create, modify, cancel, list meetings
- **Entity Extraction**: Dates, times, email addresses
- **Multi-language**: French & English support
- **Natural Conversation**: Understands various phrasings

Example: 
```
"Crée une réunion avec John et Marie demain à 14h30"
→ Intent: create
→ Attendees: [john@..., marie@...]
→ Date: tomorrow
→ Time: 14:30
```

### 2. Google Calendar Integration
- OAuth2 authentication
- Bidirectional sync
- Automatic reminder setup
- Guest invitations

### 3. Conflict Detection
- Real-time availability checking
- Automatic alerts
- Alternative time suggestions

### 4. Professional Logging
- Structured logging
- Automatic rotation
- 10-day history
- Error tracking

---

## 🧪 Testing

### Run Backend Tests
```bash
cd backend
pytest -v                      # All tests
pytest --cov=app tests/       # With coverage
pytest tests/test_chatbot.py  # Specific test
```

### Tests Included
- ✅ Chatbot intent extraction
- ✅ Entity recognition (dates, emails)
- ✅ Datetime parsing
- ✅ API authentication
- ✅ CRUD operations
- ✅ Error handling

---

## 📊 API Reference

### Authentication
```
GET  /api/auth/login         → Get OAuth2 URL
GET  /api/auth/callback      → OAuth2 callback
POST /api/auth/logout        → Logout user
GET  /api/auth/status        → Check auth status
```

### Meetings
```
GET  /api/meetings               → List all
POST /api/meetings               → Create
PUT  /api/meetings/{id}          → Update
DELETE /api/meetings/{id}        → Delete
GET  /api/meetings/{id}/conflicts → Check conflicts
```

### Chatbot
```
POST /api/chatbot/message    → Send message
GET  /api/chatbot/help       → Get help
```

---

## 🛠️ Technologies

**Backend Stack**:
- Flask 2.3.3
- Python 3.9+
- Google Calendar API
- Pytest (testing)
- Gunicorn (production server)

**Frontend Stack**:
- React 18.2.0
- Vite 5.0.0
- Tailwind CSS 3.3.0
- Zustand (state management)
- Axios (HTTP client)
- React Router v6

**Infrastructure**:
- Docker & Docker Compose
- Python virtual environment
- Node.js npm

---

## 📈 Future Enhancements

Priority roadmap:
- [ ] Advanced NLP with spaCy/NLTK
- [ ] Meeting room scheduling
- [ ] Slack/Teams integration
- [ ] Mobile app
- [ ] Analytics dashboard
- [ ] Email notifications
- [ ] Zoom/Meet integration
- [ ] Recurring meetings
- [ ] Meeting templates

---

## 🐛 Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| "No module named 'google'" | `pip install google-auth-oauthlib google-api-python-client` |
| CORS errors | Verify `FRONTEND_URL` in backend `.env` |
| Port already in use | Change port or kill process: `lsof -ti:5000 \| xargs kill` |
| Google API errors | Check `credentials.json` exists and token isn't expired |
| Frontend blank page | Check console for errors, verify API_URL in `.env` |

---

## 📚 File Descriptions

### Backend Files

**app/__init__.py**
- Factory pattern implementation
- Blueprint registration
- Error handlers

**app/config.py**
- Environment-based configuration
- Development, testing, production configs
- Database and API settings

**app/logger.py**
- Structured logging setup
- File rotation (10MB/file)
- Console + file output

**app/chatbot.py**
- NLP engine
- Intent & entity extraction
- Response generation
- DateTime parsing

**app/google_calendar.py**
- Google Calendar API wrapper
- Event CRUD operations
- Conflict detection
- Attendee management

**app/routes/auth.py**
- OAuth2 flow
- Token management
- Session handling

**app/routes/meeting.py**
- Meeting endpoints
- Conflict checking
- Validation

**app/routes/chatbot.py**
- Message processing
- Help endpoint

### Frontend Files

**src/store.js** (Zustand)
- Global state management
- API calls
- Data persistence

**src/services/api.js**
- Axios instance
- Request/response interceptors
- Auth error handling

**src/services/chatbot.js**
- Chatbot API methods
- Message processing

**src/components/**
- Reusable UI components
- Form components
- Display components

**src/pages/**
- Page-level components
- Routing structure
- Layout management

---

## 🔐 Security Features

✅ OAuth2 authentication  
✅ CORS enabled  
✅ Session management  
✅ Environment variables for secrets  
✅ HTTPS ready (in production)  
✅ SQL injection protection (no direct SQL)  
✅ CSRF token support  

---

## 📝 Code Examples

### Create a Meeting (Frontend)
```javascript
const { createMeeting } = useStore()

await createMeeting({
  title: 'Team Standup',
  start_time: '2025-02-12T14:00:00',
  end_time: '2025-02-12T14:30:00',
  attendees: ['john@example.com']
})
```

### Chat with Bot (Frontend)
```javascript
const result = await chatbotService.processMessage(
  "Create a meeting tomorrow at 3pm"
)
// Returns: { intent: 'create', entities: {...}, message: '...' }
```

### Check Conflicts (Backend)
```python
conflicts = manager.check_conflict(
  service,
  start_time=datetime(2025, 2, 12, 14, 0),
  end_time=datetime(2025, 2, 12, 15, 0)
)
```

---

## 📞 Support & Contact

- **Repository**: GitHub (your-username/ProjetChatbot)
- **Issues**: GitHub Issues for bug reports
- **Documentation**: See README.md, SETUP.md, CONTRIBUTING.md
- **Email**: yassmeissa@example.com (optional)

---

## 📄 License

MIT License - Feel free to use and modify

---

## 🎓 Learning Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [React Documentation](https://react.dev/)
- [Google Calendar API](https://developers.google.com/calendar)
- [Tailwind CSS](https://tailwindcss.com/)
- [Python Testing](https://docs.pytest.org/)

---

## ✨ Project Highlights

✅ **Full-stack implementation** with modern frameworks  
✅ **Production-ready** code with error handling  
✅ **Comprehensive documentation** for easy onboarding  
✅ **Well-tested** with unit tests and coverage  
✅ **Scalable architecture** with separation of concerns  
✅ **Beautiful UI** with modern design patterns  
✅ **Secure authentication** using OAuth2  
✅ **Containerized** for easy deployment  

---

**Created**: 11 February 2026  
**Project Period**: August 2025 – December 2025  
**Status**: ✅ Complete and Production Ready

**Happy Coding! 🚀**
