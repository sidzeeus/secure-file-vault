import jwt
from src.config import settings

def verify_token(auth_header: str) -> dict:
    """Extracts and verifies JWT token from Authorization header."""
    if not auth_header or not auth_header.startswith("Bearer "):
        raise ValueError("Missing or invalid Authorization header")
    
    token = auth_header.split(" ")[1]
    try:
        # In production, use RS256 with JWKS from Cognito or Auth0
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=["HS256"])
        return payload
    except jwt.ExpiredSignatureError:
        raise ValueError("Token has expired")
    except jwt.InvalidTokenError:
        raise ValueError("Invalid token")
