#!/bin/bash
# scripts/stop_all.sh - Arrête tous les services

echo "╔══════════════════════════════════════════════════════════════╗"
echo "║                 🛑 ARRÊT DES SERVICES C2                      ║"
echo "╚══════════════════════════════════════════════════════════════╝"

# Arrêter le serveur C2
echo "[1/3] Arrêt du serveur C2..."
pkill -f "core/server.py" && echo "     ✅ Serveur arrêté" || echo "     ⚠️  Serveur non trouvé"

# Arrêter l'interface web
echo "[2/3] Arrêt de l'interface web..."
pkill -f "web/app.py" && echo "     ✅ Interface web arrêtée" || echo "     ⚠️  Interface non trouvée"

# Arrêter les agents
echo "[3/3] Arrêt des agents..."
pkill -f "agents/agent.py" && echo "     ✅ Agents arrêtés" || echo "     ⚠️  Agents non trouvés"
pkill -f "start_agent.sh" && echo "     ✅ Script agent arrêté" || echo "     ⚠️  Script agent non trouvé"

echo ""
echo "✅ Tous les services sont arrêtés"
