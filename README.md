# Chatbot de Gestion des Réunions et Séminaires

Un chatbot full-stack pour planifier, gérer et organiser des réunions et séminaires avec intégration Google Calendar API, détection des conflits et système de rappels automatisés.

## 📋 Fonctionnalités

### Gestion des Réunions
- ✅ **Créer** des réunions/séminaires avec détails complets
- ✅ **Modifier** les réunions existantes
- ✅ **Annuler** les réunions
- ✅ **Envoyer** invitations et rappels automatiques aux participants
- ✅ **Lister** toutes les réunions planifiées

### Intégration Google Calendar
- 🔐 Authentification OAuth2 sécurisée
- 📅 Synchronisation bidirectionnelle avec Google Calendar
- 🔄 Import/Export automatique des événements

### Détection des Conflits
- ⚠️ Détection automatique des conflits d'horaire
- 📢 Notifications en temps réel
- 💡 Suggestions d'alternatives horaires

### Chatbot Intelligent
- 💬 Interface conversationnelle naturelle
- 🎯 Reconnaissance des intents (créer, modifier, annuler, lister)
- 🏷️ Extraction automatique des entités (dates, heures, emails)
- 🌍 Support du français et de l'anglais
- 📝 Aide contextuelle intégrée

### Logging et Monitoring
- 📊 Logs structurés avec rotation automatique
- 🔍 Traçabilité complète des opérations
- �� Métriques d'utilisation

## 🛠️ Stack Technologique

### Backend
- **Framework**: Flask (Python)
- **APIs**: Google Calendar API, REST APIs
- **Authentication**: OAuth2 (Google)
- **Logging**: Python logging avec rotation
- **Testing**: Pytest

### Frontend
- **Framework**: React 18
- **Build Tool**: Vite
- **Styling**: Tailwind CSS
- **State Management**: Zustand
- **HTTP Client**: Axios
- **Routing**: React Router v6
- **Date Handling**: date-fns

### Devops
- **Container**: Docker (optional)
- **Deployment**: Gunicorn (backend), Vite (frontend)

## 📁 Structure du Projet

```
ProjetChatbot/
├── backend/
│   ├── app/
│   │   ├── __init__.py           # Factory pattern
│   │   ├── config.py             # Configuration (Dev/Prod/Test)
│   │   ├── logger.py             # Logging setup
│   │   ├── chatbot.py            # Logique du chatbot
│   │   ├── google_calendar.py    # Intégration Google Calendar
│   │   └── routes/
│   │       ├── __init__.py       # Blueprints
│   │       ├── auth.py           # OAuth2 routes
│   │       ├── meeting.py        # Meeting management routes
│   │       └── chatbot.py        # Chatbot routes
│   ├── tests/
│   │   ├── conftest.py           # Pytest fixtures
│   │   ├── test_chatbot.py       # Chatbot tests
│   │   └── test_routes.py        # Routes tests
│   ├── app.py                    # Entry point
│   ├── requirements.txt          # Dependencies
│   └── .env.example              # Environment variables
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Navbar.jsx
│   │   │   ├── ChatbotInterface.jsx
│   │   │   ├── MeetingCard.jsx
│   │   │   └── MeetingForm.jsx
│   │   ├── pages/
│   │   │   ├── LoginPage.jsx
│   │   │   ├── DashboardPage.jsx
│   │   │   ├── ChatbotPage.jsx
│   │   │   └── MeetingsPage.jsx
│   │   ├── services/
│   │   │   ├── api.js           # Axios instance
│   │   │   └── chatbot.js       # Chatbot API service
│   │   ├── App.jsx
│   │   ├── store.js             # Zustand store
│   │   ├── main.jsx
│   │   └── index.css
│   ├── public/
│   ├── index.html
│   ├── vite.config.js
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   ├── package.json
│   └── .env.example
│
└── README.md
```

## 🚀 Installation et Démarrage

### Prérequis
- Python 3.9+
- Node.js 16+
- Compte Google avec API Calendar activée

### Configuration Google Calendar API

1. Aller sur [Google Cloud Console](https://console.cloud.google.com/)
2. Créer un nouveau projet
3. Activer l'API Google Calendar
4. Créer des identifiants OAuth2 (Web application)
5. Télécharger le fichier JSON et le renommer en `credentials.json`

### Backend Setup

```bash
cd backend

# Créer un environnement virtuel
python -m venv venv
source venv/bin/activate  # macOS/Linux
# ou
venv\Scripts\activate  # Windows

# Installer les dépendances
pip install -r requirements.txt

# Configurer les variables d'environnement
cp .env.example .env
# Éditer .env avec vos configurations Google Calendar API

# Placer le fichier credentials.json dans le répertoire backend
cp /chemin/vers/credentials.json ./credentials.json

# Lancer le serveur
python app.py
```

Le backend sera accessible à `http://localhost:5000`

### Frontend Setup

```bash
cd frontend

# Installer les dépendances
npm install

# Configurer les variables d'environnement
cp .env.example .env

# Lancer le serveur de développement
npm run dev
```

Le frontend sera accessible à `http://localhost:3000`

## 🧪 Tests

### Backend
```bash
cd backend

# Lancer tous les tests
pytest

# Avec rapport de couverture
pytest --cov=app tests/

# Tests spécifiques
pytest tests/test_chatbot.py -v
pytest tests/test_routes.py -v
```

### Frontend
```bash
cd frontend

# Lancer les tests (à configurer avec Vitest)
npm run test
```

## 📚 Utilisation du Chatbot

### Commandes Disponibles

#### Créer une réunion
```
"Crée une réunion demain à 14:30"
"Organise un séminaire le 23/02/2025 de 9h à 12h"
"Planifie une réunion avec john@example.com et marie@example.com"
```

#### Modifier une réunion
```
"Modifie la réunion de 14:30 à 15:00"
"Reschedule la réunion de demain à jeudi"
"Change l'heure de la réunion"
```

#### Annuler une réunion
```
"Annule la réunion de 14:30"
"Supprime le séminaire de demain"
"Delete la réunion"
```

#### Lister les réunions
```
"Montre moi mes réunions"
"Quels sont les événements de demain?"
"List all meetings"
```

#### Vérifier les conflits
```
"Y a-t-il des conflits demain?"
"Suis-je libre à 14:00?"
"Vérifier la disponibilité"
```

#### Obtenir de l'aide
```
"Aide"
"Help"
"Comment utiliser le chatbot?"
```

## 🔐 Authentification

Le projet utilise OAuth2 avec Google:

1. L'utilisateur clique sur "Connexion avec Google"
2. Redirection vers Google pour l'authentification
3. Google redirige vers `/auth/callback` avec un code
4. Le backend échange le code pour un token d'accès
5. Le token est stocké en session
6. L'utilisateur peut accéder aux endpoints sécurisés

## 📊 API Endpoints

### Authentication
- `GET /api/auth/login` - Initier la connexion OAuth2
- `GET /api/auth/callback` - Callback OAuth2
- `POST /api/auth/logout` - Déconnexion
- `GET /api/auth/status` - Vérifier le statut d'authentification

### Meetings
- `GET /api/meetings` - Lister les réunions
- `POST /api/meetings` - Créer une réunion
- `PUT /api/meetings/<id>` - Modifier une réunion
- `DELETE /api/meetings/<id>` - Supprimer une réunion
- `GET /api/meetings/<id>/conflicts` - Vérifier les conflits

### Chatbot
- `POST /api/chatbot/message` - Envoyer un message au chatbot
- `GET /api/chatbot/help` - Obtenir de l'aide

## 📝 Fichiers de Logs

Les logs sont sauvegardés dans le répertoire `backend/logs/`:
- Format: `chatbot_YYYYMMDD.log`
- Rotation automatique (10MB par fichier)
- Historique des 10 derniers jours

## 🐛 Dépannage

### Erreur: "No credentials found"
- Vérifiez que `credentials.json` est dans le répertoire backend
- Vérifiez que l'API Google Calendar est activée

### Erreur: "CORS error"
- Vérifiez que `FRONTEND_URL` est correct dans `.env`
- Vérifiez que le frontend et le backend tournent sur les bons ports

### Google Calendar API non accessible
- Vérifiez que le token n'a pas expiré
- Vérifiez les permissions OAuth2

## 📈 Améliorations Futures

- [ ] Intégration Slack/Teams pour les notifications
- [ ] IA avancée pour la compréhension du langage naturel (NLP)
- [ ] Système de recommandation d'horaires
- [ ] Support des salles de réunion et ressources
- [ ] Export iCal
- [ ] Templates de réunions
- [ ] Historique et analytics
- [ ] Support multilingue avancé
- [ ] Application mobile
- [ ] Intégration Zoom/Meet

## 📄 Licence

MIT

## 👨‍💻 Auteur

Yassmeissa

## 📞 Support

Pour toute question ou problème, veuillez ouvrir une issue sur le repository GitHub.

---

**Période du projet**: 08.2025 – 12.2025

**Technologies principales**: Python, JavaScript, REST APIs, Google Calendar API
