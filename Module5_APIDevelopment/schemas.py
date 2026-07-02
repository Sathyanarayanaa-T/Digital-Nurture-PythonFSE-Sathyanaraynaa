from pydantic import BaseModel, Field, EmailStr, ConfigDict

# ==============================================================================
# Pydantic Schemas for User Data Validation and Serialization
# ==============================================================================
#
# Pydantic vs SQLAlchemy ORM:
# - SQLAlchemy ORM Models (models.py) represent the structure of tables in the
#   database (state, columns, types, constraints).
# - Pydantic Schemas (schemas.py) define the API contract: what clients can send (input)
#   and what the API returns (output), along with request validation rules.
#
# Below, we map these two layers together cleanly.

class UserBase(BaseModel):
    """
    Shared attributes for a User resource.
    
    This base class ensures validation for fields that are common across
    incoming requests (create/update) and outgoing responses.
    """
    username: str = Field(
        ...,
        min_length=3,
        max_length=50,
        description="Unique username. Must be between 3 and 50 characters."
    )
    email: EmailStr = Field(
        ...,
        description="A valid email address. Handled automatically by Pydantic's EmailStr validator."
    )

class UserCreate(UserBase):
    """
    Schema for creating a new User.
    
    Includes the raw password field. Since we never store plain text passwords
    in the database, this password field is validated here at the boundary and 
    will be hashed before inserting into the database model.
    """
    password: str = Field(
        ...,
        min_length=8,
        description="Plain text password. Must be at least 8 characters long."
    )

class UserUpdate(BaseModel):
    """
    Schema for updating an existing User.
    
    All fields are optional because the client may perform a partial update (PATCH/PUT).
    """
    username: str | None = Field(
        default=None,
        min_length=3,
        max_length=50,
        description="Updated unique username."
    )
    email: EmailStr | None = Field(
        default=None,
        description="Updated valid email address."
    )
    password: str | None = Field(
        default=None,
        min_length=8,
        description="Updated plain text password."
    )

class UserResponse(UserBase):
    """
    Schema for serializing a User object in API responses.
    
    This schema dictates what data is returned to the client:
    - It includes the auto-incremented database `id`.
    - It inherits `username` and `email` from `UserBase`.
    - Crucially, it EXCLUDES `hashed_password` (and `password`), ensuring sensitive
      credentials never leak through the API.
    """
    id: int = Field(
        ...,
        description="The auto-incremented primary key assigned by PostgreSQL."
    )

    # ConfigDict allows Pydantic to read data from SQLAlchemy ORM models.
    # By default, Pydantic expects a dictionary. With 'from_attributes=True',
    # Pydantic will attempt to read attributes directly from the database object
    # (e.g., `user_orm.username` instead of `user_orm["username"]`).
    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "username": "sathyanarayana",
                "email": "sathya@example.com"
            }
        }
    )
