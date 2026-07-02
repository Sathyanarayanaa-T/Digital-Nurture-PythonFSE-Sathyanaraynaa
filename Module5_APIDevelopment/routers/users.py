import jwt
from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from Module5_APIDevelopment.database import get_db
from Module5_APIDevelopment.models import User
from Module5_APIDevelopment.schemas import UserCreate, UserUpdate, UserResponse
from Module5_APIDevelopment.auth import (
    verify_password, 
    get_password_hash, 
    create_access_token, 
    SECRET_KEY, 
    ALGORITHM
)

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

# Define OAuth2 bearer scheme pointing to the login token URL.
# This tells FastAPI to extract the authorization header as "Bearer <JWT_TOKEN>".
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="users/login")

# ==============================================================================
# Dependency for Route Protection
# ==============================================================================

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    """
    FastAPI dependency to extract, decode, and validate the Bearer token.
    
    If the token is valid, it retrieves the user from the database.
    If the token is invalid, expired, or the user does not exist,
    it raises a 401 Unauthorized exception.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        # Decode the JWT token using the secret key and expected HS256 algorithm
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except jwt.PyJWTError:
        # Catch any JWT-related parsing, format, or expiration issues
        raise credentials_exception

    user = db.query(User).filter(User.username == username).first()
    if user is None:
        raise credentials_exception
    return user

# ==============================================================================
# Authentication / Login Endpoints
# ==============================================================================

@router.post("/login", status_code=status.HTTP_200_OK)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """
    Login endpoint exchanging username and password for a JWT token.
    
    Accepts form-encoded username and password fields (OAuth2 standard).
    Verifies user credentials and returns a bearer access token.
    """
    # Fetch user from PostgreSQL database
    user = db.query(User).filter(User.username == form_data.username).first()
    
    # Verify user existence and password validity
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
    # Generate JWT token with sub set to username
    access_token = create_access_token(data={"sub": user.username})
    return {
        "access_token": access_token, 
        "token_type": "bearer"
    }

# ==============================================================================
# User Management CRUD Endpoints (Protected or Public)
# ==============================================================================

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user_in: UserCreate, db: Session = Depends(get_db)):
    """
    Create a new user (Registration).
    
    This route remains public to allow new users to register.
    Hashes the plain text password using bcrypt.
    """
    # Check if username already exists
    existing_username = db.query(User).filter(User.username == user_in.username).first()
    if existing_username:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already registered."
        )
        
    # Check if email already exists
    existing_email = db.query(User).filter(User.email == user_in.email).first()
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered."
        )

    # Save secure model instance
    db_user = User(
        username=user_in.username,
        email=user_in.email,
        hashed_password=get_password_hash(user_in.password)  # Use passlib bcrypt hashing
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@router.get("/", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """
    Retrieve all user records from the database.
    
    - Protected: Requires a valid bearer token.
    """
    return db.query(User).all()

@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """
    Retrieve a specific user record by their ID.
    
    - Protected: Requires a valid bearer token.
    """
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID {user_id} not found."
        )
    return db_user

@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user_in: UserUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """
    Update an existing user's details.
    
    - Protected: Requires a valid bearer token.
    """
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID {user_id} not found."
        )

    update_data = user_in.model_dump(exclude_unset=True)
    
    for key, value in update_data.items():
        if key == "username":
            conflict = db.query(User).filter(User.username == value, User.id != user_id).first()
            if conflict:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Username is already in use by another account."
                )
            db_user.username = value
        elif key == "email":
            conflict = db.query(User).filter(User.email == value, User.id != user_id).first()
            if conflict:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email is already in use by another account."
                )
            db_user.email = value
        elif key == "password":
            db_user.hashed_password = get_password_hash(value)  # Re-hash password

    db.commit()
    db.refresh(db_user)
    return db_user

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """
    Delete a user record from the database.
    
    - Protected: Requires a valid bearer token.
    """
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID {user_id} not found."
        )
    db.delete(db_user)
    db.commit()
    return None
