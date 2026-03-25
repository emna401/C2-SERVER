#!/bin/bash
# scripts/monitor.sh - Surveillance en temps réel

clear

while true; do
    clear
    echo "╔══════════════════════════════════════════════════════════════╗"
    echo "║              📊 MONITORING C2 SERVER - $(date '+%H:%M:%S')              ║"
    echo "╚══════════════════════════════════════════════════════════════╝"
    echo ""
    
    # Vérifier le serveur
    if pgrep -f "core/server.py" > /dev/null; then
        echo "✅ Serveur C2:        ACTIF (PID: $(pgrep -f core/server.py))"
    else
        echo "❌ Serveur C2:        INACTIF"
    fi
    
    # Vérifier l'interface web
    if pgrep -f "web/app.py" > /dev/null; then
        echo "✅ Interface web:     ACTIF (PID: $(pgrep -f web/app.py))"
    else
        echo "❌ Interface web:     INACTIF"
    fi
    
    # Vérifier les agents
    AGENT_COUNT=$(pgrep -f "agents/agent.py" | wc -l)
    if [ $AGENT_COUNT -gt 0 ]; then
        echo "✅ Agents:            $AGENT_COUNT actif(s)"
    else
        echo "⚠️  Agents:            Aucun"
    fi
    
    echo ""
    echo "📝 Derniers logs (serveur):"
    echo "────────────────────────────────────────────────────────────"
    tail -5 logs/c2_server.log 2>/dev/null || echo "Aucun log"
    
    echo ""
    echo "📊 Connexions actives:"
    echo "────────────────────────────────────────────────────────────"
    netstat -an | grep 4443 | grep ESTABLISHED | wc -l | xargs echo "   Agents connectés:"
    
    sleep 5
done
