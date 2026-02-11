# Meeting Chatbot - Setup Guide

## 🎯 Quick Start Guide

### Step 1: Clone and Setup Google Calendar API

1. **Get Google Credentials**
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a new project
   - Enable Google Calendar API
   - Create OAuth2 credentials (Web application)
   - Download JSON and save as `backend/credentials.json`

### Step 2: Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env
# Edit .env with your Google Calendar credentials

# Run server
python app.py
```

✅ Backend running on `http://localhost:5000`

### Step 3: Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Setup environment
cp .env.example .env

# Run development server
npm run dev
```

✅ Frontend running on `http://localhost:3000`

## 🧪 Running Tests

### Backend Tests
```bash
cd backend
pytest -v                    # All tests
pytest --cov=app tests/     # With coverage
pytest tests/test_chatbot.py -v  # Specific test
```

### Frontend Tests
```bash
cd frontend
npm run test  # Run tests with Vitest
```

## 📱 Using the Application

1. **Open** `http://localhost:3000` in your browser
2. **Click** "Connexion avec Google"
3. **Authenticate** with your Google account
4. **Use** the chatbot interface to:
   - Create meetings: "Crée une réunion demain à 14:30"
   - Check schedule: "Montre moi mes réunions"
   - Detect conflicts: "Y a-t-il des conflits?"

## 🐳 Docker Setup (Optional)

```bash
# Build and run with Docker Compose
docker-compose up --build

# Backend will be on http://localhost:5000
# Frontend will be on http://localhost:3000
```

## 📋 Common Tasks

### Add a new route
1. Create handler in `backend/app/routes/module.py`
2. Register blueprint in `backend/app/__init__.py`
3. Add tests in `backend/tests/test_routes.py`

### Add a new React component
1. Create component in `frontend/src/components/`
2. Import in the page that uses it
3. Style with Tailwind CSS

### Add a new dependency

**Backend:**
```bash
cd backend
pip install package_name
pip freeze > requirements.txt
```

**Frontend:**
```bash
cd frontend
npm install package-name
```

## ⚠️ Common Issues

| Issue | Solution |
|-------|----------|
| "No credentials found" | Check `credentials.json` exists in backend |
| CORS errors | Verify `FRONTEND_URL` in `.env` |
| Google API errors | Check token isn't expired, verify permissions |
| Port already in use | Change port in `.env` or kill process |

## 📖 Project Structure

```
backend/          → Python Flask server
├── app/          → Application code
├── tests/        → Unit tests
└── logs/         → Application logs

frontend/         → React application
├── src/
│  ├── components/
│  ├── pages/
│  └── services/
└── public/       → Static assets
```

## 🚀 Deployment

### Production Build

**Backend:**
```bash
cd backend
gunicorn --bind 0.0.0.0:5000 --workers 4 app:app
```

**Frontend:**
```bash
cd frontend
npm run build
# Deploy dist/ folder to CDN or static server
```

## 📞 Support

For issues, check:
1. Logs in `backend/logs/`
2. Console output in browser DevTools
3. GitHub issues on the repository
