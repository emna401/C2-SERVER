#!/usr/bin/env python3
# core/database.py - Base de données SQLite pour historique permanent

import sqlite3
import json
import os
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_path=None):
        if db_path is None:
            db_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'c2_database.db')
        self.db_path = db_path
        self.init_db()
        
    def init_db(self):
        """Initialiser la base de données avec toutes les tables"""
        with sqlite3.connect(self.db_path) as conn:
            # Table des agents
            conn.execute('''
                CREATE TABLE IF NOT EXISTS agents (
                    id TEXT PRIMARY KEY,
                    ip TEXT,
                    hostname TEXT,
                    os TEXT,
                    first_seen TIMESTAMP,
                    last_seen TIMESTAMP,
                    status TEXT,
                    metadata TEXT
                )
            ''')
            
            # Table des commandes
            conn.execute('''
                CREATE TABLE IF NOT EXISTS commands (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    agent_id TEXT,
                    command TEXT,
                    result TEXT,
                    timestamp TIMESTAMP,
                    status TEXT,
                    duration REAL,
                    FOREIGN KEY (agent_id) REFERENCES agents(id)
                )
            ''')
            
            # Table des fichiers téléchargés
            conn.execute('''
                CREATE TABLE IF NOT EXISTS files (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    agent_id TEXT,
                    filename TEXT,
                    content BLOB,
                    size INTEGER,
                    timestamp TIMESTAMP,
                    FOREIGN KEY (agent_id) REFERENCES agents(id)
                )
            ''')
            
            # Table des sessions
            conn.execute('''
                CREATE TABLE IF NOT EXISTS sessions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    agent_id TEXT,
                    connected_at TIMESTAMP,
                    disconnected_at TIMESTAMP,
                    duration INTEGER,
                    FOREIGN KEY (agent_id) REFERENCES agents(id)
                )
            ''')
            
            conn.commit()
            
    def save_agent(self, agent_id, ip, hostname=None, os=None, metadata=None):
        """Sauvegarder ou mettre à jour un agent"""
        with sqlite3.connect(self.db_path) as conn:
            # Vérifier si l'agent existe
            cursor = conn.execute('SELECT id FROM agents WHERE id = ?', (agent_id,))
            exists = cursor.fetchone()
            
            if exists:
                conn.execute('''
                    UPDATE agents SET 
                        ip = ?, hostname = ?, os = ?, last_seen = ?, status = ?, metadata = ?
                    WHERE id = ?
                ''', (ip, hostname, os, datetime.now(), 'active', 
                      json.dumps(metadata) if metadata else None, agent_id))
            else:
                conn.execute('''
                    INSERT INTO agents (id, ip, hostname, os, first_seen, last_seen, status, metadata)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ''', (agent_id, ip, hostname, os, datetime.now(), datetime.now(), 
                      'active', json.dumps(metadata) if metadata else None))
            conn.commit()
            
    def save_command(self, agent_id, command, result, status='success', duration=0):
        """Sauvegarder une commande exécutée"""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute('''
                INSERT INTO commands (agent_id, command, result, timestamp, status, duration)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (agent_id, command, result[:10000], datetime.now(), status, duration))
            conn.commit()
            
    def save_file(self, agent_id, filename, content):
        """Sauvegarder un fichier téléchargé"""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute('''
                INSERT INTO files (agent_id, filename, content, size, timestamp)
                VALUES (?, ?, ?, ?, ?)
            ''', (agent_id, filename, content, len(content), datetime.now()))
            conn.commit()
            
    def save_session(self, agent_id, connected_at, disconnected_at=None):
        """Sauvegarder une session de connexion"""
        with sqlite3.connect(self.db_path) as conn:
            if disconnected_at:
                duration = int((disconnected_at - connected_at).total_seconds())
                conn.execute('''
                    INSERT INTO sessions (agent_id, connected_at, disconnected_at, duration)
                    VALUES (?, ?, ?, ?)
                ''', (agent_id, connected_at, disconnected_at, duration))
            else:
                conn.execute('''
                    INSERT INTO sessions (agent_id, connected_at)
                    VALUES (?, ?)
                ''', (agent_id, connected_at))
            conn.commit()
            
    def get_agent_history(self, agent_id, limit=100):
        """Récupérer l'historique des commandes d'un agent"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute('''
                SELECT timestamp, command, result, status 
                FROM commands 
                WHERE agent_id = ? 
                ORDER BY timestamp DESC 
                LIMIT ?
            ''', (agent_id, limit))
            return cursor.fetchall()
            
    def get_all_agents(self):
        """Récupérer tous les agents"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute('''
                SELECT id, ip, hostname, os, first_seen, last_seen, status 
                FROM agents 
                ORDER BY last_seen DESC
            ''')
            return cursor.fetchall()
            
    def get_statistics(self):
        """Obtenir des statistiques"""
        with sqlite3.connect(self.db_path) as conn:
            stats = {}
            
            cursor = conn.execute('SELECT COUNT(*) FROM agents')
            stats['total_agents'] = cursor.fetchone()[0]
            
            cursor = conn.execute('SELECT COUNT(*) FROM commands')
            stats['total_commands'] = cursor.fetchone()[0]
            
            cursor = conn.execute('SELECT COUNT(*) FROM files')
            stats['total_files'] = cursor.fetchone()[0]
            
            cursor = conn.execute('''
                SELECT COUNT(*) FROM commands WHERE timestamp > datetime('now', '-24 hours')
            ''')
            stats['commands_24h'] = cursor.fetchone()[0]
            
            return stats
