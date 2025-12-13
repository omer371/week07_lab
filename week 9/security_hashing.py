# File: security_hashing.py
# Purpose: Helper functions for secure password hashing using bcrypt.

import bcrypt
import os

def hash_password(password: str) -> str:
    """
    Hashes a plaintext password using bcrypt.
    Returns the hash as a string (decoded from bytes).
    """
    # bcrypt.gensalt() generates a salt, which is incorporated into the hash
    hashed_bytes = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    return hashed_bytes.decode('utf-8')

def check_password(password: str, hashed_password: str) -> bool:
    """
    Checks a plaintext password against a stored bcrypt hash.
    Returns True if they match, False otherwise.
    """
    try:
        # Both the plaintext password and the stored hash must be encoded to bytes for checkpw
        return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))
    except ValueError:
        # Handle case where the stored hash might be invalid (e.g., wrong format)
        return False

# Example usage (for testing purposes)
if __name__ == '__main__':
    test_password = "securepassword123"
    
    hashed = hash_password(test_password)
    print(f"Original Password: {test_password}")
    print(f"Hashed Password: {hashed}")
    
    # Test correct password
    print(f"Check 'securepassword123': {check_password('securepassword123', hashed)}")
    
    # Test incorrect password
    print(f"Check 'wrongpassword': {check_password('wrongpassword', hashed)}")