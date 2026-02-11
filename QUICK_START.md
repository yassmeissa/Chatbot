# 🚀 Guide de Démarrage Rapide

## Prérequis

- Python 3.9+
- Node.js 16+
- npm 8+

## Installation rapide

### 1. Backend Setup (Python)

```bash
cd backend

# Installer les dépendances
pip install -r requirements.txt

# (Optionnel) Créer un virtualenv
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# ou: venv\Scripts\activate  # Windows
```

### 2. Frontend Setup (Node.js)

```bash
cd frontend

# Installer les dépendances
npm install
```

## Développement

### Démarrer le backend

```bash
cd backend
python app.py
# Serveur disponible sur: http://localhost:5000
```

### Démarrer le frontend

```bash
cd frontend
npm run dev
# Interface disponible sur: http://localhost:3000
```

## Tests

### Tests Backend (Pytest)

```bash
cd backend

# Tous les tests
pytest

# Tests verbose
pytest -v

# Un fichier spécifique
pytest tests/test_chatbot.py

# Un test spécifique
pytest tests/test_chatbot.py::TestMeetingChatbot::test_extract_intent_create
```

### Build Frontend (Vite)

```bash
cd frontend

# Dev build avec HMR
npm run dev

# Production build
npm run build

# Preview du build
npm run preview
```

## Configuration

### Créer fichier .env

#### Backend (`backend/.env`)
```bash
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key-here

# Google OAuth
GOOGLE_CLIENT_ID=your-client-id
GOOGLE_CLIENT_SECRET=your-client-secret
GOOGLE_REDIRECT_URI=http://localhost:5000/api/auth/callback

# Database (optionnel)
DATABASE_URL=sqlite:///meetings.db
```

#### Frontend (`frontend/.env`)
```bash
VITE_API_URL=http://localhost:5000
VITE_GOOGLE_CLIENT_ID=your-client-id
```

## Architecture

```
ProjetChatbot/
├── backend/
│   ├── app/
│   │   ├── __init__.py          # Factory pattern
│   │   ├── config.py            # Configuration
│   │   ├── logger.py            # Logging
│   │   ├── chatbot.py           # NLP engine
│   │   ├── google_calendar.py   # Google API wrapper
│   │   └── routes/
│   │       ├── auth.py          # OAuth2
│   │       ├── meeting.py       # CRUD meetings
│   │       └── chatbot.py       # Chat endpoints
│   ├── tests/                   # Pytest tests
│   ├── app.py                   # Entry point
│   └── requirements.txt         # Dependencies
│
├── frontend/
│   ├── src/
│   │   ├── pages/               # React pages
│   │   ├── components/          # React components
│   │   ├── services/            # API clients
│   │   ├── App.jsx              # Main router
│   │   ├── main.jsx             # Entry point
│   │   └── store.js             # Zustand state
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── index.html
│
└── docker-compose.yml           # Multi-container setup
```

## API Endpoints

### Auth
- `GET /api/auth/status` - Vérifier l'authentification
- `GET /api/auth/login` - Login avec Google (redirect)
- `GET /api/auth/callback` - OAuth callback
- `POST /api/auth/logout` - Logout

### Meetings
- `GET /api/meetings` - Lister les réunions
- `POST /api/meetings` - Créer une réunion
- `GET /api/meetings/<id>` - Détails d'une réunion
- `PUT /api/meetings/<id>` - Mettre à jour
- `DELETE /api/meetings/<id>` - Supprimer

### Chatbot
- `GET /api/chatbot/help` - Aide sur les commandes
- `POST /api/chatbot/message` - Traiter un message
  - Body: `{"message": "Crée une réunion demain à 14:30"}`

## Exemples d'utilisation du Chatbot

### Créer une réunion
```
"Crée une réunion demain à 14:30 avec john@example.com"
```

### Annuler une réunion
```
"Annule la réunion de 14:30"
```

### Lister les réunions
```
"Montre moi mes réunions"
```

### Vérifier les conflits
```
"Y a-t-il des conflits demain?"
```

### Aide
```
"Aide"
```

## Docker

### Build et run avec Docker Compose

```bash
# Build
docker-compose build

# Run
docker-compose up

# Backend: http://localhost:5000
# Frontend: http://localhost:3000
```

## Troubleshooting

### Port 5000 déjà utilisé
```bash
# Trouver le process
lsof -i :5000

# Ou utiliser un autre port
FLASK_ENV=development FLASK_DEBUG=True python app.py --port 5001
```

### Port 3000 déjà utilisé
```bash
npm run dev -- --port 3001
```

### Dépendances cassées
```bash
# Backend
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Frontend
rm -rf node_modules package-lock.json
npm install
```

### Google OAuth not working
- Vérifier que `GOOGLE_CLIENT_ID` et `GOOGLE_CLIENT_SECRET` sont dans `.env`
- Vérifier que `GOOGLE_REDIRECT_URI` correspond à `http://localhost:5000/api/auth/callback`
- Vérifier que l'application est enregistrée dans Google Cloud Console

## Performance

### Frontend
- Vite HMR: ~100ms reload
- Production bundle: ~251KB (gzipped: ~82KB)
- 948 modules transformés

### Backend
- Réponse moyenne API: <50ms
- Tests: 19 tests en 0.16s

## Documentation supplémentaire

- 📖 `README.md` - Overview complet
- 📋 `SETUP.md` - Installation détaillée
- 🏗️ `ARCHITECTURE.md` - Design decisions
- ✅ `CHECKLIST.md` - Tâches de développement
- ❓ `FAQ.md` - Questions fréquentes
- 📝 `TEST_REPORT.md` - Rapport de test

## Support

Pour les problèmes:
1. Vérifier la documentation
2. Consulter les logs: `tail -f backend/logs/app.log`
3. Vérifier les tests: `pytest -v tests/`
4. Déboguer avec Firefox DevTools / Chrome DevTools

---

**Happy coding!** 🎉
