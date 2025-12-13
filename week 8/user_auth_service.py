# File: user_auth_service.py
# Purpose: Placeholder for basic authentication logic using hardcoded values.

# Simulate a simple user database lookup (Week 8 style)
MOCK_USERS = {
    "analyst": {"password": "password123", "role": "user"},
    "admin": {"password": "adminpass", "role": "admin"},
}

def verify_simple_login(username: str, password: str) -> dict or None:
    """
    Simulates checking credentials against a simple mock list.
    """
    if username in MOCK_USERS:
        if MOCK_USERS[username]['password'] == password:
            return {
                "username": username,
                "role": MOCK_USERS[username]['role']
            }
    return None

# NOTE: In Week 9, this function would be replaced entirely by SQL and bcrypt hashing.