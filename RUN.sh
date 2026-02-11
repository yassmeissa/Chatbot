#!/bin/bash

# 🤖 Script de lancement du Chatbot de Gestion des Réunions

echo "=================================================="
echo "🤖 CHATBOT DE GESTION DES RÉUNIONS"
echo "=================================================="
echo ""

# Couleurs
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Fonction pour nettoyer les ports
cleanup() {
    echo -e "${YELLOW}🧹 Nettoyage des ports...${NC}"
    lsof -i :5000 | grep -v COMMAND | awk '{print $2}' | xargs kill -9 2>/dev/null || true
    lsof -i :3000 | grep -v COMMAND | awk '{print $2}' | xargs kill -9 2>/dev/null || true
    sleep 1
}

# Nettoyer les vieux processus
cleanup

# Lancer le backend Flask
echo -e "${BLUE}📡 Lancement du serveur Flask (port 5000)...${NC}"
cd /Users/yassmeissa/ProjetChatbot/backend

# Vérifier que les dépendances sont installées
if ! python3 -c "import flask" 2>/dev/null; then
    echo -e "${YELLOW}📦 Installation des dépendances...${NC}"
    pip install -r requirements.txt -q
fi

# Lancer Flask en arrière-plan
FLASK_ENV=development python3 app.py > /tmp/flask.log 2>&1 &
FLASK_PID=$!
echo -e "${GREEN}✅ Flask lancé (PID: $FLASK_PID)${NC}"

# Attendre le démarrage du serveur
sleep 3

# Vérifier que Flask répond
if curl -s http://localhost:5000/api/auth/status > /dev/null 2>&1; then
    echo -e "${GREEN}✅ Backend répondant sur http://localhost:5000${NC}"
else
    echo -e "${YELLOW}⚠️  Backend ne répond pas encore...${NC}"
    sleep 2
fi

echo ""
echo "=================================================="
echo -e "${GREEN}✅ PROJET LANCÉ AVEC SUCCÈS!${NC}"
echo "=================================================="
echo ""
echo -e "${BLUE}🌐 Interface Web:${NC}"
echo "   📱 Open: file:///Users/yassmeissa/ProjetChatbot/backend/test_chatbot.html"
echo ""
echo -e "${BLUE}📡 API Backend:${NC}"
echo "   🔗 http://localhost:5000"
echo "   📝 Help: http://localhost:5000/api/chatbot/help"
echo ""
echo -e "${BLUE}💬 Commandes utiles:${NC}"
echo "   • aide"
echo "   • Crée une réunion demain à 14:30"
echo "   • Montre moi mes réunions"
echo "   • Annule la réunion de 14:30"
echo "   • Y a-t-il des conflits demain?"
echo ""
echo -e "${YELLOW}📋 Logs:${NC}"
echo "   • Backend: tail -f /tmp/flask.log"
echo ""
echo -e "${YELLOW}🛑 Pour arrêter:${NC}"
echo "   • Tapez: kill $FLASK_PID"
echo ""

# Garder le script en cours d'exécution
wait $FLASK_PID
