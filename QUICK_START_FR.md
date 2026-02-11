# 🚀 GUIDE DE DÉMARRAGE RAPIDE

## 📋 Sommaire
1. [Démarrage rapide](#démarrage-rapide)
2. [Accès à l'interface](#accès-à-linterface)
3. [Commandes du chatbot](#commandes-du-chatbot)
4. [Exemples d'utilisation](#exemples-dutilisation)
5. [API Endpoints](#api-endpoints)
6. [Dépannage](#dépannage)

---

## 🚀 Démarrage Rapide

### Option 1: Script automatisé (Recommandé)
```bash
cd /Users/yassmeissa/ProjetChatbot
chmod +x START.sh
./START.sh
```

Le script va automatiquement:
- ✅ Lancer le serveur Flask (Backend) sur `http://localhost:5000`
- ✅ Lancer Vite avec React (Frontend) sur `http://localhost:3000`
- ✅ Afficher les URLs d'accès

### Option 2: Démarrage manuel

**Terminal 1 - Backend Flask:**
```bash
cd /Users/yassmeissa/ProjetChatbot/backend
python3 app.py
```

**Terminal 2 - Frontend React:**
```bash
cd /Users/yassmeissa/ProjetChatbot/frontend
npm install  # Si première fois
npm run dev
```

**Terminal 3 - Interface HTML simple (Optionnel):**
```bash
# Ouvrez simplement ce fichier dans votre navigateur:
/Users/yassmeissa/ProjetChatbot/chatbot-interface.html
```

---

## 🌐 Accès à l'Interface

### 1️⃣ Interface Web React (Recommandée)
```
🌍 http://localhost:3000
```
- Interface moderne et responsive
- Authentification Google OAuth2
- Gestion complète des réunions
- Chat en temps réel

### 2️⃣ Interface HTML Simple (Test rapide)
```
📄 Ouvrez: /Users/yassmeissa/ProjetChatbot/chatbot-interface.html
   dans votre navigateur (Ctrl+O)
```
- Pas d'installation nécessaire
- Test immédiat du chatbot
- Interface légère et rapide

### 3️⃣ API REST directe
```
🔌 http://localhost:5000
```
- Documentation: http://localhost:5000/api/chatbot/help
- Commande curl: `curl http://localhost:5000/api/auth/status`

---

## 💬 Commandes du Chatbot

| Commande | Intention | Exemples |
|----------|-----------|----------|
| **aide** | Obtenir de l'aide | "aide", "help", "comment ça marche?" |
| **crée** | Créer une réunion | "crée une réunion demain à 14:30" |
| **annule** | Annuler une réunion | "annule la réunion de 14:30" |
| **modifie** | Modifier une réunion | "modifie la réunion de 14:30 à 15:00" |
| **montre** | Lister les réunions | "montre moi mes réunions" |
| **conflits** | Vérifier les conflits | "y a-t-il des conflits demain?" |

---

## 📝 Exemples d'Utilisation

### Exemple 1: Obtenir de l'aide
```
👤 Vous:  aide
🤖 Bot:   Voici l'aide - je suis un chatbot de gestion des réunions.
          Voici ce que je peux faire:
          - Créer une réunion: "Crée une réunion demain à 14:30"
          - Annuler une réunion: "Annule la réunion de 14:30"
          - Modifier une réunion: "Modifie la réunion de 14:30 à 15:00"
          - Lister les réunions: "Montre moi mes réunions"
          - Vérifier les conflits: "Y a-t-il des conflits demain?"
```

### Exemple 2: Créer une réunion
```
👤 Vous:  crée une réunion demain à 14:30 avec jean@example.com et marie@example.com
🤖 Bot:   Je vais créer une réunion avec les détails suivants:
          - title: crée une réunion demain à 14:30 avec jean@example.com et marie@example.com
          
📋 Intent: create
👥 Participants: ['jean@example.com', 'marie@example.com']
📅 Date: demain
⏰ Heure: 14:30
```

### Exemple 3: Lister les réunions
```
👤 Vous:  montre moi mes réunions
🤖 Bot:   Voici vos réunions à venir:
          
📋 Intent: list
```

### Exemple 4: Annuler une réunion
```
👤 Vous:  annule la réunion de 14:30
🤖 Bot:   La réunion a été annulée avec succès.

📋 Intent: cancel
```

### Exemple 5: Vérifier les conflits
```
👤 Vous:  y a-t-il des conflits demain?
🤖 Bot:   Voici les conflits détectés:

📋 Intent: conflicts
```

---

## 🔌 API Endpoints

### Authentication
```
GET /api/auth/status
  Retourne: {"authenticated": false}
  
POST /api/auth/login
  Body: {"code": "oauth_code"}
  
POST /api/auth/logout
  Retourne: {"message": "Logged out successfully"}
```

### Chatbot
```
GET /api/chatbot/help
  Retourne: {"help": "...liste des commandes..."}
  
POST /api/chatbot/message
  Header: Authorization: Bearer token
  Body: {"message": "votre message"}
  Retourne: {
    "response": "réponse du bot",
    "intent": "create|cancel|update|list|conflicts|help|unknown",
    "entities": {
      "title": null,
      "date": null,
      "start_time": null,
      "attendees": ["email@example.com"]
    }
  }
```

### Meetings (Sécurisé - Nécessite authentification)
```
GET /api/meetings
  Header: Authorization: Bearer token
  Retourne: [{"id": "...", "title": "...", ...}]
  
POST /api/meetings
  Header: Authorization: Bearer token
  Body: {"title": "...", "start_time": "...", "end_time": "..."}
  
PUT /api/meetings/{id}
  Header: Authorization: Bearer token
  Body: {...modifications...}
  
DELETE /api/meetings/{id}
  Header: Authorization: Bearer token
```

---

## 🧪 Test avec curl

### Test 1: Statut d'authentification
```bash
curl http://localhost:5000/api/auth/status
# Retour: {"authenticated":false}
```

### Test 2: Aide du chatbot
```bash
curl http://localhost:5000/api/chatbot/help
# Retour: {"help":"...commandes..."}
```

### Test 3: Message au chatbot (sans authentification)
```bash
curl -X POST http://localhost:5000/api/chatbot/message \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer test_token" \
  -d '{"message": "aide"}'
```

### Test 4: Créer une réunion (nécessite authentification)
```bash
curl -X POST http://localhost:5000/api/meetings \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer real_token" \
  -d '{
    "title": "Team Meeting",
    "start_time": "2026-02-12T14:30:00",
    "end_time": "2026-02-12T15:30:00"
  }'
```

---

## ⚙️ Configuration

### Variables d'environnement
Créez un fichier `.env` dans `/backend`:

```bash
# Copier depuis le template
cp backend/.env.example backend/.env

# Puis éditer avec vos paramètres:
FLASK_ENV=development
SECRET_KEY=votre_clé_secrète
GOOGLE_CLIENT_ID=votre_client_id
GOOGLE_CLIENT_SECRET=votre_secret
FRONTEND_URL=http://localhost:3000
```

---

## 🔍 Dépannage

### Problem: "Serveur non disponible"
```bash
# Vérifier que Flask est lancé
curl http://localhost:5000/api/auth/status

# Si erreur, relancer le backend
cd backend && python3 app.py
```

### Problem: "Module not found"
```bash
# Installer les dépendances
cd backend
pip install -r requirements.txt

cd ../frontend
npm install
```

### Problem: "Port 3000 ou 5000 en utilisation"
```bash
# Trouver le processus
lsof -i :3000  # Frontend
lsof -i :5000  # Backend

# Tuer le processus
kill -9 <PID>
```

### Problem: "CORS error"
Assurez-vous que le frontend URL est correcte dans `.env`:
```bash
FRONTEND_URL=http://localhost:3000
```

### Problem: "Google API error"
Configurez vos identifiants Google dans `.env`:
```bash
GOOGLE_CLIENT_ID=xxx
GOOGLE_CLIENT_SECRET=xxx
GOOGLE_REDIRECT_URI=http://localhost:5000/auth/callback
```

---

## 📊 Vérifier le Statut

### Logs en temps réel
```bash
# Backend
tail -f backend/logs/app.log

# Frontend (Vite)
# L'output s'affiche dans le terminal
```

### Tests automatisés
```bash
cd backend
python -m pytest tests/ -v
# 19/19 tests ✅
```

---

## 🎯 Prochaines étapes

1. **Authentification Google**: Configurez OAuth2 pour une vraie authentification
2. **Base de données**: Connectez à PostgreSQL pour persister les données
3. **Notifications**: Configurez les rappels de réunions
4. **Déploiement**: Déployez sur Heroku, Railway, ou votre serveur

---

## 📚 Documentation Complète

- **Architecture**: Voir `ARCHITECTURE.md`
- **Setup détaillé**: Voir `SETUP.md`
- **FAQ**: Voir `FAQ.md`
- **Checklist**: Voir `CHECKLIST.md`

---

**✨ Bon usage du Chatbot! 🤖**

