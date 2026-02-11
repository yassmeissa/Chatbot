# 🗓️ Configuration Google Calendar

## 🎯 Objectif

Intégrer votre chatbot avec Google Calendar pour que les réunions créées s'affichent automatiquement dans votre calendrier.

---

## 📋 Étape 1: Créer un Projet Google Cloud

### 1.1 Accédez à Google Cloud Console
- Allez à: https://console.cloud.google.com/
- Créez un **nouveau projet**
- Nommez-le: `ChatbotReunions`

### 1.2 Activez Google Calendar API
- Dans le menu, allez à **APIs et services** → **Bibliothèque**
- Cherchez **"  **
- Cliquez dessus et appuyez sur **"Activer"**

---

## 📝 Étape 2: Créer les Identifiants OAuth2

### 2.1 Créer un écran de consentement
- Allez à **APIs et services** → **Écran de consentement OAuth**
- Sélectionnez **"Externe"**
- Remplissez les champs requis:
  - **Nom de l'application**: Chatbot Réunions
  - **E-mail du support**: votre_email@gmail.com

### 2.2 Créer les identifiants OAuth2
- Allez à **APIs et services** → **Identifiants**
- Cliquez sur **"Créer des identifiants"** → **"ID client OAuth 2.0"**
- Type d'application: **Application Web**
- Autorisations redirects:
  ```
  http://localhost:5000/api/auth/callback
  http://localhost:3000/auth/callback
  ```

### 2.3 Copier vos identifiants
Vous recevrez:
- **Client ID**
- **Client Secret**

---

## 🔐 Étape 3: Configurer le Fichier .env

### 3.1 Ouvrez `/backend/.env`

```bash
# Google Calendar API Configuration
GOOGLE_CLIENT_ID=VOTRE_CLIENT_ID_ICI.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=VOTRE_CLIENT_SECRET_ICI
GOOGLE_REDIRECT_URI=http://localhost:5000/api/auth/callback
```

### 3.2 Remplacez les valeurs
- Collez votre **Client ID**
- Collez votre **Client Secret**

---

## 🚀 Étape 4: Tester l'Intégration

### 4.1 Redémarrez le backend
```bash
cd /Users/yassmeissa/ProjetChatbot/backend
python3 app.py
```

### 4.2 Testez l'authentification OAuth2
```bash
curl http://localhost:5000/api/auth/login
```

### 4.3 Créez une réunion via API
```bash
curl -X POST http://localhost:5000/api/meeting/test/create \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Réunion de test",
    "start_time": "2026-02-15T14:30:00",
    "end_time": "2026-02-15T15:30:00",
    "attendees": ["exemple@gmail.com"]
  }'
```

---

## 📊 Résultat Attendu

### Réponse API:
```json
{
  "success": true,
  "message": "Meeting creation request received",
  "meeting": {
    "title": "Réunion de test",
    "start_time": "2026-02-15T14:30:00",
    "end_time": "2026-02-15T15:30:00",
    "attendees": ["exemple@gmail.com"]
  }
}
```

### Dans Google Calendar:
La réunion devrait s'afficher dans votre calendrier Google! 🎉

---

## 🔗 Endpoints Disponibles

### Authentification
- `GET /api/auth/login` - Redirection OAuth2
- `GET /api/auth/callback` - Callback après authentification
- `POST /api/auth/logout` - Déconnexion

### Réunions (Authentifiées)
- `GET /api/meeting` - Lister les réunions
- `POST /api/meeting` - Créer une réunion
- `PUT /api/meeting/<id>` - Modifier une réunion
- `DELETE /api/meeting/<id>` - Supprimer une réunion
- `POST /api/meeting/check-conflicts` - Vérifier les conflits

### Test (Public)
- `POST /api/meeting/test/create` - Tester la création

---

## 🐛 Dépannage

### "Invalid Client ID"
- Vérifiez que le Client ID est correct dans `.env`
- Assurez-vous que l'API Google Calendar est activée

### "Redirect URI mismatch"
- Vérifiez que l'URI dans `.env` correspond exactement à celle dans Google Cloud Console
- Port 5000 doit être correct

### "No credentials found"
- Authentifiez-vous d'abord via `/api/auth/login`
- Les credentials sont stockés en session

---

## 📚 Ressources

- [Google Cloud Console](https://console.cloud.google.com/)
- [Google Calendar API Docs](https://developers.google.com/calendar/api)
- [OAuth2 Setup Guide](https://developers.google.com/calendar/api/quickstart/python)

---

**Créé le**: 11 février 2026
**Version**: 1.0.0
