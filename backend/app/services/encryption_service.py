from cryptography.fernet import Fernet
from app.config import settings

class EncryptionService:
    def __init__(self):
        key = settings.fernet_key
        if key and len(key) >= 43 and not key.startswith("your_fernet"):
            self.fernet = Fernet(key.encode())
        else:
            print("WARNING: Using dynamically generated encryption key. Data will be lost on restart.")
            self.fernet = Fernet(Fernet.generate_key())

    def encrypt(self, data: str) -> str:
        return self.fernet.encrypt(data.encode()).decode()

    def decrypt(self, encrypted_data: str) -> str:
        return self.fernet.decrypt(encrypted_data.encode()).decode()

encryption_service = EncryptionService()
