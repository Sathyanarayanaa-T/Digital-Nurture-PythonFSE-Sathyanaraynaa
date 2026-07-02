import os
from datetime import datetime, timedelta, timezone
import jwt
from passlib.context import CryptContext

# ==============================================================================
# Security & Token Configurations
# ==============================================================================
# In production, ensure the SECRET_KEY is set via secure environment variables.
# A 32-byte hex string (e.g. generated via `openssl rand -hex 32`) is recommended.
SECRET_KEY = os.getenv(
    "JWT_SECRET_KEY", 
    "b39df7e1e695d73db32dbb1348123490710609a3cf3452c93817112001bbcf80"
)
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Initialize passlib crypt context using bcrypt hashing algorithm.
# The 'deprecated="auto"' setting handles legacy algorithm migration automatically if needed.
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# ==============================================================================
# Password Hashing Functions
# ==============================================================================

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a plain text password against a stored bcrypt hash.
    
    Args:
        plain_password: The user-supplied password string.
        hashed_password: The bcrypt hash retrieved from the database.
        
    Returns:
        True if the password matches, False otherwise.
    """
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    """
    Generate a secure bcrypt hash of a plain text password.
    
    Args:
        password: The plain text password string.
        
    Returns:
        The secure bcrypt hashed string.
    """
    return pwd_context.hash(password)

# ==============================================================================
# JWT Creation Function
# ==============================================================================

def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    """
    Generate a signed JSON Web Token (JWT) with an expiration timestamp.
    
    Args:
        data: The payload dictionary to encode (typically holds subject/username).
        expires_delta: Optional custom duration for the token's lifetime.
        
    Returns:
        The signed JWT token string.
    """
    to_encode = data.copy()
    
    # Calculate token expiration timestamp
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        
    # 'exp' is the standard JWT expiration claim registered with PyJWT
    to_encode.update({"exp": expire})
    
    # Encode and return token string
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt
