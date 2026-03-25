#!/usr/bin/env python3
# core/server_tls.py - Serveur avec TLS

import ssl
import socket
import threading
import logging
from core.server import C2Server

class C2ServerTLS(C2Server):
    def __init__(self, host='0.0.0.0', port=4443, key="ChangeThisSecretKey123!",
                 cert_file='ssl/server.crt', key_file='ssl/server.key'):
        super().__init__(host, port, key)
        self.cert_file = cert_file
        self.key_file = key_file
        
    def start(self):
        """Démarrer le serveur avec TLS"""
        try:
            # Créer socket classique
            raw_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            raw_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            raw_socket.bind((self.host, self.port))
            
            # Encapsuler avec SSL/TLS
            context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
            context.load_cert_chain(certfile=self.cert_file, keyfile=self.key_file)
            context.set_ciphers('ECDHE+AESGCM:ECDHE+CHACHA20:DHE+AESGCM:DHE+CHACHA20')
            
            self.server = context.wrap_socket(raw_socket, server_side=True)
            self.server.listen(10)
            
            logging.info(f"[+] C2 Server TLS démarré sur {self.host}:{self.port}")
            logging.info(f"[+] Certificat: {self.cert_file}")
            
            # Thread pour accepter les connexions
            accept_thread = threading.Thread(target=self.accept_connections)
            accept_thread.daemon = True
            accept_thread.start()
            
            self.console()
            
        except Exception as e:
            logging.error(f"Erreur démarrage serveur TLS: {e}")
            import sys
            sys.exit(1)
