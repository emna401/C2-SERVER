#!/usr/bin/env python3
# web/app.py - Interface web pour C2 (VERSION CORRIGÉE)

import sys
import os
import json
import threading
from datetime import datetime
from flask import Flask, render_template, request, jsonify, send_file
from flask_socketio import SocketIO, emit
import base64

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.server import C2Server

app = Flask(__name__)
app.config['SECRET_KEY'] = 'c2_web_secret_key_2024'
socketio = SocketIO(app, cors_allowed_origins="*")

# Instance globale du serveur C2
c2_server = None
command_history = []

# Fonction pour mettre à jour l'instance du serveur
def set_c2_server(server_instance):
    global c2_server
    c2_server = server_instance
    print(f"[Web] Serveur C2 lié avec {len(c2_server.agents) if c2_server else 0} agents")

@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/api/agents')
def get_agents():
    """Récupérer la liste des agents"""
    if c2_server and hasattr(c2_server, 'agents'):
        agents = []
        for agent_id, info in c2_server.agents.items():
            agents.append({
                'id': agent_id,
                'ip': info['address'],
                'port': info['port'],
                'connected_at': info['connected_at'],
                'last_seen': info['last_seen'],
                'status': 'active'
            })
        return jsonify(agents)
    return jsonify([])

@app.route('/api/command', methods=['POST'])
def send_command():
    """Envoyer une commande à un agent"""
    if not c2_server:
        return jsonify({'error': 'Server not running'}), 500
    
    data = request.json
    agent_id = data.get('agent_id')
    command = data.get('command')
    
    if agent_id and command:
        if agent_id in c2_server.agents:
            success, msg = c2_server.send_command(agent_id, command)
            
            command_history.append({
                'agent_id': agent_id,
                'command': command,
                'timestamp': datetime.now().isoformat(),
                'success': success
            })
            
            return jsonify({'success': success, 'message': msg})
        else:
            return jsonify({'error': f'Agent {agent_id} not found'}), 404
    
    return jsonify({'error': 'Missing parameters'}), 400

@app.route('/api/results/<agent_id>')
def get_results(agent_id):
    results = []
    try:
        log_file = f'logs/results_{agent_id}.txt'
        if os.path.exists(log_file):
            with open(log_file, 'r') as f:
                content = f.read()
                blocks = content.split('-'*80)
                for block in blocks:
                    if block.strip():
                        lines = block.strip().split('\n')
                        if len(lines) >= 2:
                            results.append({
                                'timestamp': lines[0],
                                'result': '\n'.join(lines[1:])
                            })
    except:
        pass
    return jsonify(results)

@app.route('/api/history')
def get_history():
    return jsonify(command_history[-50:])

@app.route('/api/download/<agent_id>/<filename>')
def download_file(agent_id, filename):
    if c2_server and agent_id in c2_server.agents:
        success, msg = c2_server.send_command(agent_id, f"download {filename}")
        return jsonify({'success': success, 'message': msg})
    return jsonify({'error': 'Agent not found'}), 404

@app.route('/api/report/generate')
def generate_report():
    try:
        from modules.report_generator import ReportGenerator
        rg = ReportGenerator()
        report_file = rg.generate_html_report()
        return jsonify({'report': report_file})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/report/download')
def download_report():
    reports = os.listdir('reports')
    if reports:
        latest = sorted(reports)[-1]
        return send_file(f'reports/{latest}', as_attachment=True)
    return jsonify({'error': 'No report found'}), 404

@socketio.on('connect')
def handle_connect():
    emit('connected', {'data': 'Connected to C2 Web Interface'})
    print('[Web] Client connected')

def start_web_interface(server_instance=None, host='0.0.0.0', port=5000):
    """Démarrer l'interface web avec une instance du serveur"""
    global c2_server
    if server_instance:
        c2_server = server_instance
        print(f"[Web] Interface web liée au serveur C2 avec {len(c2_server.agents)} agents")
    else:
        print("[Web] Attention: Serveur C2 non lié, création d'une nouvelle instance")
        c2_server = C2Server(host='0.0.0.0', port=4443, key="MySuperSecretKeyForC2Server123!")
    
    print(f"[Web] Interface web démarrée sur http://{host}:{port}")
    socketio.run(app, host=host, port=port, debug=False)

if __name__ == '__main__':
    start_web_interface()
