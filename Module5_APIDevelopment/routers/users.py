from fastapi import APIRouter, HTTPException, status
from Module5_APIDevelopment.schemas import UserCreate, UserUpdate, UserResponse

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

# In-memory database representation
# Structured as: { user_id (int): user_data (dict) }
USERS_DB: dict[int, dict] = {
    1: {
        "id": 1,
        "username": "sathya_n",
        "email": "sathya@example.com",
        "full_name": "Sathya Narayanan",
        "password": "hashed_password_123"
    },
    2: {
        "id": 2,
        "username": "alice_smith",
        "email": "alice@example.com",
        "full_name": "Alice Smith",
        "password": "hashed_password_456"
    }
}

# Counter to generate unique IDs
_id_counter = 2

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user_in: UserCreate):
    """
    Create a new user.
    
    - Checks for username/email duplication (validation).
    - Stores the user in the in-memory database.
    - Returns the created user resource (excluding the password).
    """
    global _id_counter
    
    # Check if username or email already exists
    for existing_user in USERS_DB.values():
        if existing_user["username"] == user_in.username:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username already registered."
            )
        if existing_user["email"] == user_in.email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered."
            )
            
    # Generate new ID and store
    _id_counter += 1
    new_user = {
        "id": _id_counter,
        **user_in.model_dump()
    }
    USERS_DB[_id_counter] = new_user
    return new_user

@router.get("/", response_model=list[UserResponse])
def get_users():
    """
    Retrieve all users.
    
    - Returns a list of user objects.
    """
    return list(USERS_DB.values())

@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    """
    Retrieve a specific user by their ID.
    
    - Raises a HTTP 404 exception if the user does not exist.
    """
    user = USERS_DB.get(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID {user_id} not found."
        )
    return user

@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user_in: UserUpdate):
    """
    Update an existing user's details.
    
    - Only provided fields will be updated.
    - Raises a HTTP 404 exception if the user does not exist.
    - Performs validation checks for username/email duplication if they are updated.
    """
    user = USERS_DB.get(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID {user_id} not found."
        )
        
    # Validation checks for updated unique fields
    update_data = user_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        if key in ("username", "email"):
            for other_id, other_user in USERS_DB.items():
                if other_id != user_id and other_user[key] == value:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail=f"{key.capitalize()} is already in use by another account."
                    )
                    
    # Update the user dictionary in place
    user.update(update_data)
    USERS_DB[user_id] = user
    return user

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int):
    """
    Delete a user from the in-memory database.
    
    - Returns HTTP 204 No Content on successful deletion.
    - Raises a HTTP 404 exception if the user does not exist.
    """
    if user_id not in USERS_DB:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID {user_id} not found."
        )
    del USERS_DB[user_id]
    return None
