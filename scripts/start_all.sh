#!/bin/bash
# scripts/start_all.sh - Démarre tous les services

cd ~/c2_project

# Créer les dossiers nécessaires
mkdir -p logs reports downloads ssl

echo "╔══════════════════════════════════════════════════════════════╗"
echo "║              🚀 C2 SERVER - DÉMARRAGE COMPLET                ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""

# Générer les certificats SSL si inexistants
if [ ! -f "ssl/server.crt" ]; then
    echo "[1/4] 📜 Génération des certificats SSL..."
    openssl req -x509 -newkey rsa:4096 -keyout ssl/server.key -out ssl/server.crt -days 365 -nodes -subj "/C=FR/ST=Paris/L=Paris/O=C2/CN=localhost" 2>/dev/null
    echo "     ✅ Certificats générés"
else
    echo "[1/4] ✅ Certificats SSL existants"
fi

# Démarrer le serveur C2
echo "[2/4] 🖥️  Démarrage du serveur C2..."
python3 core/server.py &
SERVER_PID=$!
echo "     ✅ Serveur démarré (PID: $SERVER_PID)"

# Attendre que le serveur soit prêt
sleep 3

# Démarrer l'interface web
echo "[3/4] 🌐 Démarrage de l'interface web..."
python3 web/app.py &
WEB_PID=$!
echo "     ✅ Interface web démarrée (PID: $WEB_PID)"

# Démarrer l'agent en arrière-plan (optionnel)
read -p "[4/4] Démarrer l'agent local? (o/n): " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Oo]$ ]]; then
    ./scripts/start_agent.sh &
    AGENT_PID=$!
    echo "     ✅ Agent démarré (PID: $AGENT_PID)"
fi

echo ""
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║                    ✅ TOUS SERVICES DÉMARRÉS                  ║"
echo "╠══════════════════════════════════════════════════════════════╣"
echo "║  🌐 Serveur C2:    http://127.0.0.1:4443 (TCP)               ║"
echo "║  🎨 Interface web: http://127.0.0.1:5000                     ║"
echo "║  📁 Logs:          logs/                                     ║"
echo "║  📊 Reports:       reports/                                  ║"
echo "╠══════════════════════════════════════════════════════════════╣"
echo "║  🔑 Clé:           MySuperSecretKeyForC2Server123!           ║"
echo "║  🛑 Arrêter:       kill $SERVER_PID $WEB_PID                 ║"
echo "╚══════════════════════════════════════════════════════════════╝"

# Attendre l'arrêt
wait
