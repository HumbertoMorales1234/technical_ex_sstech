from cryptography.fernet import Fernet
import base64
import hashlib

class StringEncryptor:
    
    @staticmethod
    def _generate_secret_key(key: str) -> bytes:
        hashed_key = hashlib.sha256(
            key.encode()
        ).digest()
        
        return base64.urlsafe_b64encode(hashed_key)
    
    @staticmethod
    def encrypt(text: str, key: str) -> str:
        secret_key = StringEncryptor._generate_secret_key(key)
        fernet = Fernet(secret_key)
        
        encrypted = fernet.encrypt(
            text.encode()
        )
        return encrypted.decode()

    
    @staticmethod
    def decrypt(encrypted_text: str, key: str) -> str:
        secret_key = StringEncryptor._generate_secret_key(key)
        fernet = Fernet(secret_key)
        decrypted = fernet.decrypt(
            encrypted_text.encode()
        )
        return decrypted.decode()