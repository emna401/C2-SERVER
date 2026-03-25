#!/usr/bin/env python3
# scripts/start_with_web.py - Version COMPLÈTE avec base de données et anti-VM

import sys
import os
import threading
import time
import signal
import json
import platform
from datetime import datetime

# Ajouter le chemin du projet
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.server import C2Server

# Import des modules additionnels (à créer)
try:
    from core.database import DatabaseManager
    DB_AVAILABLE = True
except ImportError:
    DB_AVAILABLE = False
    print("[!] Database module not available, install with: pip3 install sqlite3")

try:
    from modules.evasion.anti_vm import AntiVM
    ANTIVM_AVAILABLE = True
except ImportError:
    ANTIVM_AVAILABLE = False
    print("[!] AntiVM module not available")

# Variables globales
server = None
running = True
db = None

def signal_handler(sig, frame):
    """Gérer l'arrêt propre"""
    global running
    print("\n[!] Arrêt demandé...")
    running = False
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handler)

def start_server():
    """Démarrer le serveur C2"""
    global server
    server = C2Server(host='0.0.0.0', port=4443, key="MySuperSecretKeyForC2Server123!")
    server.start()

def start_web():
    """Démarrer l'interface web avec l'instance du serveur"""
    try:
        from flask import Flask, render_template, request, jsonify, send_file
        from flask_socketio import SocketIO, emit
        
        # Chemin absolu pour les templates
        BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        TEMPLATE_DIR = os.path.join(BASE_DIR, 'templates')
        
        app = Flask(__name__, template_folder=TEMPLATE_DIR)
        app.config['SECRET_KEY'] = 'c2_web_secret_key_2024'
        socketio = SocketIO(app, cors_allowed_origins="*")
        
        command_history = []
        
        # Initialiser la base de données si disponible
        global db
        if DB_AVAILABLE:
            db = DatabaseManager()
            print("[DB] Base de données initialisée")
        
        @app.route('/')
        def index():
            return render_template('dashboard.html')
        
        @app.route('/api/agents')
        def get_agents():
            """Récupérer les agents"""
            agents = []
            if server and hasattr(server, 'agents'):
                for agent_id, info in server.agents.items():
                    agents.append({
                        'id': agent_id,
                        'ip': info['address'],
                        'port': info['port'],
                        'connected_at': info['connected_at'],
                        'last_seen': info['last_seen'],
                        'status': 'active',
                        'hostname': info.get('hostname', 'unknown'),
                        'os': info.get('os', platform.system())
                    })
                    
                    # Sauvegarder dans la base de données
                    if DB_AVAILABLE and db:
                        try:
                            db.save_agent(
                                agent_id, 
                                info['address'], 
                                socket.gethostname(),
                                platform.system()
                            )
                        except:
                            pass
            return jsonify(agents)
        
        @app.route('/api/command', methods=['POST'])
        def send_command():
            """Envoyer une commande à un agent"""
            if not server:
                return jsonify({'error': 'Server not running'}), 500
            
            data = request.json
            agent_id = data.get('agent_id')
            command = data.get('command')
            
            print(f"[DEBUG] Commande reçue: agent={agent_id}, command={command}")
            
            if agent_id and command:
                if agent_id in server.agents:
                    # Envoyer la commande
                    success, msg = server.send_command(agent_id, command)
                    
                    command_history.append({
                        'agent_id': agent_id,
                        'command': command,
                        'timestamp': datetime.now().isoformat(),
                        'success': success
                    })
                    
                    # Sauvegarder dans la base de données
                    if DB_AVAILABLE and db and success:
                        try:
                            db.save_command(agent_id, command, msg, 'success' if success else 'failed')
                        except:
                            pass
                    
                    return jsonify({'success': success, 'message': msg})
                else:
                    return jsonify({'error': f'Agent {agent_id} not found'}), 404
            
            return jsonify({'error': 'Missing parameters'}), 400
        
        @app.route('/api/history')
        def get_history():
            """Récupérer l'historique des commandes"""
            return jsonify(command_history[-50:])
        
        @app.route('/api/history/<agent_id>')
        def get_agent_history(agent_id):
            """Récupérer l'historique d'un agent spécifique"""
            if DB_AVAILABLE and db:
                try:
                    history = db.get_agent_history(agent_id, 100)
                    return jsonify([{
                        'timestamp': h[0],
                        'command': h[1],
                        'result': h[2][:500],
                        'status': h[3]
                    } for h in history])
                except:
                    pass
            return jsonify([])
        
        @app.route('/api/stats')
        def get_stats():
            """Récupérer les statistiques"""
            stats = {
                'total_agents': len(server.agents) if server else 0,
                'total_commands': len(command_history)
            }
            
            if DB_AVAILABLE and db:
                try:
                    db_stats = db.get_statistics()
                    stats.update(db_stats)
                except:
                    pass
                    
            return jsonify(stats)
        
        @app.route('/api/check_vm')
        def check_vm():
            """Vérifier si l'environnement est une VM"""
            if ANTIVM_AVAILABLE:
                result = AntiVM.is_safe_environment()
                return jsonify(result)
            return jsonify({'safe': True, 'message': 'AntiVM module not available'})
        
        @app.route('/api/report/generate')
        def generate_report():
            """Générer un rapport"""
            try:
                REPORT_DIR = os.path.join(BASE_DIR, 'reports')
                os.makedirs(REPORT_DIR, exist_ok=True)
                
                report_file = os.path.join(REPORT_DIR, f'report_{int(time.time())}.html')
                
                # Construire le rapport
                agents_html = ""
                if server and hasattr(server, 'agents'):
                    for agent_id, info in server.agents.items():
                        agents_html += f"""
                        <div style="border:1px solid #00ff00; margin:10px; padding:10px; border-radius:5px;">
                            <h3>🤖 Agent: {agent_id}</h3>
                            <p>🌐 IP: {info['address']}:{info['port']}</p>
                            <p>🕐 Connecté: {info['connected_at']}</p>
                            <p>📡 Dernière activité: {info['last_seen']}</p>
                        </div>
                        """
                
                # Récupérer l'historique de la base de données
                history_html = ""
                if DB_AVAILABLE and db:
                    try:
                        history = db.get_agent_history('all', 20)
                        for h in history:
                            history_html += f"""
                            <div style="border-left:3px solid #00ff00; margin:5px 0; padding:5px;">
                                <span style="color:#888;">[{h[0]}]</span>
                                <span style="color:#ff0;">$ {h[1]}</span>
                                <div style="background:#000; padding:5px; margin-top:5px;">{h[2][:200]}</div>
                            </div>
                            """
                    except:
                        pass
                
                html_content = f"""
                <!DOCTYPE html>
                <html>
                <head>
                    <title>C2 Server Report</title>
                    <meta charset="UTF-8">
                    <style>
                        body {{ 
                            font-family: 'Courier New', monospace; 
                            background: linear-gradient(135deg, #0a0e27 0%, #1a1f3a 100%);
                            color: #00ff00; 
                            padding: 20px;
                            margin: 0;
                        }}
                        .container {{ max-width: 1200px; margin: 0 auto; }}
                        h1, h2 {{ color: #00ff00; text-shadow: 0 0 10px #00ff00; }}
                        .header {{
                            background: rgba(0,0,0,0.5);
                            padding: 20px;
                            border-radius: 10px;
                            margin-bottom: 20px;
                            border-bottom: 2px solid #00ff00;
                        }}
                        .stats {{
                            display: grid;
                            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                            gap: 15px;
                            margin-bottom: 20px;
                        }}
                        .stat-card {{
                            background: #1a1f3a;
                            padding: 15px;
                            border-radius: 10px;
                            text-align: center;
                        }}
                        .stat-number {{
                            font-size: 32px;
                            font-weight: bold;
                            color: #00ff00;
                        }}
                        .agent-card, .history-item {{
                            background: #0f1322;
                            border: 1px solid #00ff00;
                            border-radius: 8px;
                            margin: 10px 0;
                            padding: 15px;
                        }}
                        .timestamp {{ color: #888; font-size: 12px; }}
                        .command {{ color: #ff0; font-weight: bold; }}
                        .result {{ background: #000; padding: 10px; margin-top: 10px; white-space: pre-wrap; font-size: 11px; }}
                        hr {{ border-color: #00ff00; }}
                        footer {{ text-align: center; margin-top: 30px; padding: 20px; color: #888; }}
                    </style>
                </head>
                <body>
                    <div class="container">
                        <div class="header">
                            <h1>🔧 C2 Server Penetration Test Report</h1>
                            <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                        </div>
                        
                        <div class="stats">
                            <div class="stat-card">
                                <div class="stat-number">{len(server.agents) if server else 0}</div>
                                <div>Agents Connectés</div>
                            </div>
                            <div class="stat-card">
                                <div class="stat-number">{len(command_history)}</div>
                                <div>Commandes Exécutées</div>
                            </div>
                            <div class="stat-card">
                                <div class="stat-number">{len([c for c in command_history if c['success']])}</div>
                                <div>Commandes Réussies</div>
                            </div>
                        </div>
                        
                        <h2>📡 Agents Actifs</h2>
                        {agents_html if agents_html else '<p>Aucun agent connecté</p>'}
                        
                        <h2>📝 Historique des Commandes</h2>
                        {history_html if history_html else '<p>Aucune commande enregistrée</p>'}
                        
                        <hr>
                        <footer>
                            C2 Server Report - Generated by Custom C2 Framework<br>
                            {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
                        </footer>
                    </div>
                </body>
                </html>
                """
                
                with open(report_file, 'w', encoding='utf-8') as f:
                    f.write(html_content)
                
                return jsonify({'report': report_file, 'success': True})
                
            except Exception as e:
                return jsonify({'error': str(e), 'success': False}), 500
        
        @app.route('/api/report/download')
        def download_report():
            """Télécharger le rapport"""
            try:
                REPORT_DIR = os.path.join(BASE_DIR, 'reports')
                
                if not os.path.exists(REPORT_DIR):
                    return jsonify({'error': 'No reports directory'}), 404
                
                reports = [f for f in os.listdir(REPORT_DIR) if f.endswith('.html')]
                
                if reports:
                    latest = sorted(reports)[-1]
                    report_path = os.path.join(REPORT_DIR, latest)
                    return send_file(report_path, as_attachment=True, download_name='c2_report.html')
                
                return jsonify({'error': 'No report found'}), 404
                
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        @app.route('/api/results/<agent_id>')
        def get_results(agent_id):
            """Récupérer les résultats d'un agent"""
            results = []
            try:
                LOG_DIR = os.path.join(BASE_DIR, 'logs')
                log_file = os.path.join(LOG_DIR, f'results_{agent_id}.txt')
                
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
        
        @app.route('/api/clear_history')
        def clear_history():
            """Effacer l'historique (admin seulement)"""
            global command_history
            command_history = []
            return jsonify({'success': True})
        
        @socketio.on('connect')
        def handle_connect():
            emit('connected', {'data': 'Connected to C2 Web Interface'})
            print('[Web] Client connected')
        
        print()
        print("╔══════════════════════════════════════════════════════════════╗")
        print("║  🌐 INTERFACE WEB DÉMARRÉE                                   ║")
        print("║  📍 http://127.0.0.1:5000                                    ║")
        print(f"║  🤖 Agents connectés: {len(server.agents) if server else 0}                               ║")
        if DB_AVAILABLE:
            print("║  💾 Base de données: ACTIVE                                 ║")
        if ANTIVM_AVAILABLE:
            print("║  🛡️  Anti-VM: ACTIVE                                        ║")
        print("║  🛑 Ctrl+C pour arrêter                                      ║")
        print("╚══════════════════════════════════════════════════════════════╝")
        print()
        
        socketio.run(app, host='0.0.0.0', port=5000, debug=False)
        
    except Exception as e:
        print(f"[Web] Erreur: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

def main():
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         🚀 C2 SERVER + INTERFACE WEB - DÉMARRAGE             ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Vérifier les modules disponibles
    if DB_AVAILABLE:
        print("[✓] Base de données SQLite disponible")
    else:
        print("[!] Base de données non disponible - pip3 install sqlite3")
        
    if ANTIVM_AVAILABLE:
        print("[✓] Anti-VM module disponible")
    else:
        print("[!] Anti-VM module non disponible")
    print()
    
    # Démarrer le serveur dans un thread séparé
    print("[1] Démarrage du serveur C2 sur port 4443...")
    server_thread = threading.Thread(target=start_server)
    server_thread.daemon = True
    server_thread.start()
    
    # Attendre que le serveur soit prêt
    print("[2] Attente du serveur...")
    time.sleep(3)
    print("[3] Serveur prêt !")
    
    # Démarrer l'interface web
    start_web()

if __name__ == "__main__":
    main()
