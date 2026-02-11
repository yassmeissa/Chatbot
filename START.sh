#!/bin/bash

# Script de démarrage complet - Chatbot Gestion des Réunions

set -e

PROJECT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

echo ""
echo "======================================================================"
echo "🚀 DÉMARRAGE DU CHATBOT DE GESTION DES RÉUNIONS"
echo "======================================================================"
echo ""

# Vérifier que les répertoires existent
if [ ! -d "$PROJECT_DIR/backend" ]; then
    echo "❌ Erreur: répertoire /backend non trouvé"
    exit 1
fi

if [ ! -d "$PROJECT_DIR/frontend" ]; then
    echo "❌ Erreur: répertoire /frontend non trouvé"
    exit 1
fi

# Démarrer le backend
echo "📦 Démarrage du serveur Backend (Flask)..."
cd "$PROJECT_DIR/backend"

# Vérifier les dépendances
if ! python3 -m pip show flask &> /dev/null; then
    echo "   📥 Installation des dépendances..."
    python3 -m pip install -r requirements.txt -q
fi

# Démarrer Flask en arrière-plan
python3 app.py &
BACKEND_PID=$!
echo "   ✅ Backend lancé (PID: $BACKEND_PID)"

# Attendre que Flask soit prêt
echo "   ⏳ Attente du démarrage de Flask..."
sleep 3

# Vérifier que Flask répond
if ! curl -s http://localhost:5000/api/auth/status > /dev/null 2>&1; then
    echo "   ⚠️  Flask ne répond pas encore, attente..."
    sleep 2
fi

echo ""
echo "======================================================================"
echo "✅ BACKEND ACTIF"
echo "   📡 API: http://localhost:5000"
echo "   🔗 Statut: http://localhost:5000/api/auth/status"
echo "   📚 Help: http://localhost:5000/api/chatbot/help"
echo "======================================================================"
echo ""

# Démarrer le frontend
echo "📦 Démarrage de l'interface Frontend (React/Vite)..."
cd "$PROJECT_DIR/frontend"

# Vérifier les dépendances
if ! [ -d "node_modules" ]; then
    echo "   📥 Installation des dépendances npm..."
    npm install -q
fi

# Démarrer Vite en arrière-plan
npm run dev &
FRONTEND_PID=$!
echo "   ✅ Frontend lancé (PID: $FRONTEND_PID)"

echo ""
echo "======================================================================"
echo "✅ FRONTEND ACTIF"
echo "   🌐 Interface: http://localhost:3000 (Vite Dev Server)"
echo "======================================================================"
echo ""

echo "======================================================================"
echo "🎉 CHATBOT COMPLÈTEMENT DÉMARRÉ!"
echo "======================================================================"
echo ""
echo "📍 ACCÉDEZ À L'APPLICATION:"
echo "   Web UI:  http://localhost:3000"
echo "   API:     http://localhost:5000"
echo ""
echo "💬 TESTEZ LE CHATBOT:"
echo "   • Tapez: 'aide' pour voir les commandes"
echo "   • Tapez: 'crée une réunion demain à 14:30'"
echo "   • Tapez: 'montre moi mes réunions'"
echo ""
echo "🛑 ARRÊTER LES SERVEURS:"
echo "   kill $BACKEND_PID    (Backend)"
echo "   kill $FRONTEND_PID   (Frontend)"
echo ""
echo "⌨️  Appuyez sur Ctrl+C pour arrêter ce script"
echo "======================================================================"
echo ""

# Garder le script actif
wait

