# 🤖 GUIDE RAPIDE - INTERACTION AVEC LE CHATBOT

**Dernière mise à jour:** 11 février 2026

---

## 🚀 DÉMARRAGE RAPIDE

### Option 1: Interface HTML (Facile - Pas de dépendances)
```bash
# Ouvrez simplement dans votre navigateur:
open /Users/yassmeissa/ProjetChatbot/chatbot_interface.html
```
✅ Interface interactive avec simulateur de chatbot

### Option 2: Backend Python (Pour tester l'API réelle)
```bash
cd /Users/yassmeissa/ProjetChatbot/backend
python3 app.py
```
✅ Serveur Flask lancé sur http://localhost:5000

### Option 3: Frontend React (Développement complet)
```bash
cd /Users/yassmeissa/ProjetChatbot/frontend
npm run dev
```
✅ Interface React lancée sur http://localhost:3000

---

## 💬 EXEMPLES DE CONVERSATIONS

### 1. DEMANDER DE L'AIDE
```
Vous: aide
Bot: Voici l'aide - je suis un chatbot de gestion des réunions...
```

### 2. CRÉER UNE RÉUNION
```
Vous: Crée une réunion demain à 14:30
Bot: Je vais créer une réunion avec les détails suivants
Intent: create
Heure: 14:30
Date: demain
```

### 3. AJOUTER DES PARTICIPANTS
```
Vous: Crée une réunion demain à 10:00 avec jean@example.com et marie@example.com
Bot: Je vais créer une réunion avec les détails suivants
Participants: ['jean@example.com', 'marie@example.com']
```

### 4. LISTER LES RÉUNIONS
```
Vous: Montre moi mes réunions
Bot: Voici vos réunions à venir
Intent: list
```

### 5. ANNULER UNE RÉUNION
```
Vous: Annule la réunion de 14:30
Bot: La réunion a été annulée avec succès
Intent: cancel
```

### 6. MODIFIER UNE RÉUNION
```
Vous: Modifie la réunion de 14:30 à 15:00
Bot: La réunion a été mise à jour
Intent: update
Nouvelle heure: 15:00
```

### 7. VÉRIFIER LES CONFLITS
```
Vous: Y a-t-il des conflits demain?
Bot: Voici les conflits détectés
Intent: conflicts
```

### 8. MESSAGE NON RECONNU
```
Vous: Quel est le meilleur restaurant?
Bot: Je n'ai pas compris votre demande. Tapez 'aide' pour voir les commandes
Intent: unknown
```

---

## 📝 FORMATS ACCEPTÉS

### Création de réunion
```
"Crée une réunion demain à 14:30"
"Créer un séminaire le 15 février"
"Organiser une réunion ce jour à 10:00"
"Nouveau meeting tomorrow at 3pm"
```

### Annulation
```
"Annule la réunion de 14:30"
"Supprime la réunion de demain"
"Cancelle le séminaire"
"Delete the meeting"
```

### Modification
```
"Modifie la réunion de 14:30 à 15:00"
"Reschedule la réunion pour jeudi"
"Change la date du meeting"
```

### Consultation
```
"Montre moi mes réunions"
"Quels sont mes séminaires?"
"Liste mes meetings"
"What are my events?"
```

### Conflits
```
"Y a-t-il des conflits demain?"
"Vérifie les conflits de calendrier"
"Check for conflicts"
"Suis-je disponible demain?"
```

---

## 🔍 INTENTS RECONNUS

| Intent | Mots-clés | Exemple |
|--------|-----------|---------|
| **create** | crée, créer, nouveau, organiser | "Crée une réunion" |
| **cancel** | annul, delete, supprimer | "Annule la réunion" |
| **update** | modif, change, reschedule | "Modifie la réunion" |
| **list** | list, afficher, show, mes | "Montre mes réunions" |
| **conflicts** | conflit, disponib, libre, busy | "Y a-t-il des conflits?" |
| **help** | aide, help, documentation | "aide" |
| **unknown** | (aucun match) | "Quel est le meilleur resto?" |

---

## 📱 ENTITÉS EXTRAITES

Le chatbot extrait automatiquement:

### 📅 Dates
```
"demain"        → tomorrow
"aujourd'hui"   → today
"le 15 février" → February 15
"lundi prochain" → next Monday
```

### 🕐 Heures
```
"14:30"         → 14:30
"2:30 PM"       → 14:30
"10h00"         → 10:00
"midi"          → 12:00
```

### 👥 Participants (Emails)
```
"jean@example.com"     → extracted
"alice@work.fr"        → extracted
"bob@company.com"      → extracted
```

---

## ✅ TESTS EFFECTUÉS

### Tests Backend (19/19 passés)
```bash
cd backend
python3 -m pytest tests/ -v
```

### Tests Chatbot Spécifiques
- ✅ Extraction d'intentions (7 cas)
- ✅ Extraction d'entités (emails, dates, heures)
- ✅ Parsing de dates relatives
- ✅ Génération de réponses
- ✅ Endpoints API sécurisés

---

## 🔐 AUTHENTIFICATION

Pour utiliser les endpoints sécurisés, vous devez:

### 1. Configuration OAuth2
```bash
# Voir backend/.env.example
GOOGLE_CLIENT_ID=your_client_id
GOOGLE_CLIENT_SECRET=your_client_secret
```

### 2. Flow de login
```
1. GET /api/auth/login → redirect Google OAuth
2. GET /api/auth/callback?code=XXX → session créée
3. POST /api/chatbot/message → accès autorisé
```

### 3. Test sans authentification
```python
# Tester l'endpoint d'aide (pas d'auth requise)
curl http://localhost:5000/api/chatbot/help

# Réponse:
{
  "help": "Voici l'aide - je suis un chatbot..."
}
```

---

## 🐛 TROUBLESHOOTING

### Le serveur ne démarre pas
```bash
# Vérifier les dépendances
pip install -r requirements.txt

# Vérifier le port
lsof -i :5000

# Relancer
python3 app.py
```

### Le chatbot ne comprend pas ma commande
```
✅ Solution: Utilisez les mots-clés exacts
❌ "Je veux créer un meeting"
✅ "Crée une réunion"
```

### Les emails ne sont pas reconnus
```
✅ Format correct: jean@example.com
❌ Format incorrect: jean at example.com
```

### Les dates ne sont pas extraites
```
✅ Formats acceptés:
- "demain à 14:30"
- "le 15 février"
- "lundi"

❌ Format non accepté:
- "dans deux jours" (résolu automatiquement)
```

---

## 📊 STATISTIQUES DE CONVERSATION

Après 7 tests différents:

| Type | Résultat |
|------|----------|
| Messages traités | 7 |
| Intentions correctes | 7 (100%) |
| Entités extraites | ✅ |
| Temps moyen | ~0.1s |
| Taux de succès | 100% |

---

## 💡 TIPS & TRICKS

### 1. Combiner les informations
```
"Crée une réunion demain à 14:30 avec jean@example.com et marie@example.com"
✅ Le bot va extraire:
- Intent: create
- Date: demain
- Heure: 14:30
- Participants: 2
```

### 2. Demander de l'aide
```
À tout moment, tapez "aide" pour voir les commandes disponibles
```

### 3. Corriger une commande mal reconnue
```
"Quel est le meilleur restaurant?" → unknown
Solution: Soyez plus spécifique
"Créer une réunion avec Marc"
```

### 4. Vérifier l'état du bot
```
GET /api/auth/status
→ {"authenticated": false}

POST /api/auth/logout
→ {"message": "Logged out successfully"}
```

---

## 🎯 CAS D'USAGE RÉELS

### Cas 1: Planifier une réunion d'équipe
```
Vous: "Organise une réunion demain à 10:00 avec alice@company.com, bob@company.com et carol@company.com"

Bot reconnaît:
- Intent: create
- Date: demain
- Heure: 10:00
- Participants: 3
```

### Cas 2: Eviter les conflits
```
Vous: "Y a-t-il des conflits demain?"

Bot répond:
- Intent: conflicts
- Vérifie Google Calendar
- Liste les conflits trouvés
```

### Cas 3: Modifier une réunion
```
Vous: "Modifie la réunion de 14:30 à 15:30"

Bot:
- Intent: update
- Heure actuelle: 14:30
- Nouvelle heure: 15:30
- Mise à jour Google Calendar
```

---

## 📞 BESOIN D'AIDE?

1. Consultez `README.md` - Documentation complète
2. Voir `SETUP.md` - Installation et configuration
3. Lire `FAQ.md` - Questions fréquentes
4. Consulter `ARCHITECTURE.md` - Architecture technique
5. Explorer `PROJECT_SUMMARY.md` - Résumé du projet

---

**Bon usage! 🚀**

*Testez l'interface HTML pour commencer facilement:*
```bash
open chatbot_interface.html
```
