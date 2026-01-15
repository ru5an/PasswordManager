import os
import base64
import secrets
import hashlib
import string
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

class CryptoManager:
    def __init__(self):
        self.salt = None

    def generate_salt(self):
        return os.urandom(16)
    
    def hash_password(self, password: str, salt: bytes) -> str:
        return hashlib.sha256(salt + password.encode()).hexdigest()

    def get_key_from_password(self, password: str, salt: bytes) -> bytes:
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=480000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
        return key

    def encrypt(self, message: str, key) -> bytes:
        f = Fernet(key)
        return f.encrypt(message.encode())

    def decrypt(self, token: bytes, key: bytes) -> str:
        f = Fernet(key)
        return f.decrypt(token).decode()
    
    def generate_random_password(self, length=12, use_upper=True, use_digits=True, use_symbols=True):
        chars = string.ascii_lowercase
        if use_upper: chars += string.ascii_uppercase
        if use_digits: chars += string.digits
        if use_symbols: chars += "!@#$%^&*()-_=+"
        
        return ''.join(secrets.choice(chars) for _ in range(length))

crypto_manager = CryptoManager()

