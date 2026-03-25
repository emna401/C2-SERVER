#!/usr/bin/env python3
# core/crypto.py - Chiffrement avancé

import os
import base64
import hashlib
import hmac
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding

class CryptoManager:
    def __init__(self, key=None):
        self.key = key or os.urandom(32)
        
    def encrypt_aes_gcm(self, plaintext):
        """Chiffrement AES-256-GCM"""
        iv = os.urandom(12)
        cipher = Cipher(algorithms.AES(self.key), modes.GCM(iv), backend=default_backend())
        encryptor = cipher.encryptor()
        
        ciphertext = encryptor.update(plaintext.encode()) + encryptor.finalize()
        
        return base64.b64encode(iv + encryptor.tag + ciphertext).decode()
        
    def decrypt_aes_gcm(self, ciphertext_b64):
        """Déchiffrement AES-256-GCM"""
        data = base64.b64decode(ciphertext_b64)
        iv = data[:12]
        tag = data[12:28]
        ciphertext = data[28:]
        
        cipher = Cipher(algorithms.AES(self.key), modes.GCM(iv, tag), backend=default_backend())
        decryptor = cipher.decryptor()
        
        plaintext = decryptor.update(ciphertext) + decryptor.finalize()
        return plaintext.decode()
        
    def encrypt_aes_cbc(self, plaintext):
        """Chiffrement AES-256-CBC avec padding"""
        iv = os.urandom(16)
        cipher = Cipher(algorithms.AES(self.key), modes.CBC(iv), backend=default_backend())
        encryptor = cipher.encryptor()
        
        padder = padding.PKCS7(128).padder()
        padded_data = padder.update(plaintext.encode()) + padder.finalize()
        
        ciphertext = encryptor.update(padded_data) + encryptor.finalize()
        
        return base64.b64encode(iv + ciphertext).decode()
        
    def generate_hmac(self, data):
        """Générer HMAC-SHA256"""
        return hmac.new(self.key, data.encode(), hashlib.sha256).hexdigest()
        
    def verify_hmac(self, data, signature):
        """Vérifier HMAC"""
        expected = self.generate_hmac(data)
        return hmac.compare_digest(expected, signature)
