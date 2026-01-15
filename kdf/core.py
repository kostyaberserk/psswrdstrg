import os
from dotenv import load_dotenv, set_key
from pathlib import Path
# from kdf.auth import AuthKey
# from kdf.enc import EncKey


class Salt:
    def __init__(self, salt: str = None):
        self.salt = salt
        load_dotenv()

    def readable_salt(self):
        _salt = self.salt
        return _salt.hex()
    
    def byte_salt(self):
        if self.salt is None:
            self.salt = os.urandom(16)
            return self.salt
        
    def store_salt(self):
        self.env = Path('.') / '.env'
        self.key = "SALT"
        self.value = self.readable_salt()

        if self.key not in os.environ:
            set_key(str(self.env), self.key, self.value)
  
        
    def load_salt(self):
        self.salt = bytes.fromhex(os.getenv("SALT"))
        return self.salt