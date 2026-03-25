#!/bin/bash
# scripts/generate_agent.sh - Générer un agent personnalisé

if [ $# -ne 3 ]; then
    echo "Usage: $0 <SERVER_IP> <PORT> <KEY>"
    echo "Exemple: $0 192.168.1.100 4443 MySecretKey"
    exit 1
fi

SERVER_IP=$1
PORT=$2
KEY=$3

# Créer l'agent avec la configuration
cat > ~/c2_project/agents/custom_agent.py << EOF
#!/usr/bin/env python3
# Agent généré automatiquement

SERVER_IP = "$SERVER_IP"
SERVER_PORT = $PORT
SECRET_KEY = "$KEY"

$(cat ~/c2_project/agents/agent.py | tail -n +$(($(grep -n 'if __name__' ~/c2_project/agents/agent.py | cut -d: -f1) - 1)))
EOF

echo "[+] Agent généré: ~/c2_project/agents/custom_agent.py"
echo "[+] Pour l'utiliser: python3 ~/c2_project/agents/custom_agent.py"
