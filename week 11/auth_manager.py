from typing import Optional
from models.user import User
from services.database_manager import DatabaseManager
import bcrypt 

class BcryptHasher:
    """Helper class to abstract bcrypt operations."""

    @staticmethod
    def hash_password(plain: str) -> str:
        """Hashes a plain-text password using bcrypt."""
        return bcrypt.hashpw(plain.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    @staticmethod
    def check_password(plain: str, hashed: str) -> bool:
        """Verifies a plain-text password against a stored hash."""
        return bcrypt.checkpw(plain.encode('utf-8'), hashed.encode('utf-8'))

class AuthManager:
    """Handles user registration and login."""
    
    def __init__(self, db: DatabaseManager):
        self._db = db
        self.hasher = BcryptHasher()

    def register_user(self, username: str, password: str, role: str = "user"):
        """Creates a new user account with a hashed password."""
        password_hash = self.hasher.hash_password(password)
        self._db.execute_query(
            "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
            (username, password_hash, role),
        )

    def login_user(self, username: str, password: str) -> Optional[User]:
        """Authenticates a user and returns a User object on success."""
        row = self._db.fetch_one(
            "SELECT username, password_hash, role FROM users WHERE username = ?",
            (username,),
        )
        
        if row is None:
            return None
        
        username_db, password_hash_db, role_db = row
        
        if self.hasher.check_password(password, password_hash_db):
            return User(username_db, password_hash_db, role_db)
            
        return None