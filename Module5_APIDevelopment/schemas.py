from pydantic import BaseModel, Field, EmailStr, ConfigDict

class UserBase(BaseModel):
    """
    Base schema containing shared attributes for a User resource.
    """
    username: str = Field(..., min_length=3, max_length=50, description="Unique username of the user.")
    email: EmailStr = Field(..., description="Valid email address of the user.")
    full_name: str | None = Field(default=None, max_length=100, description="Full name of the user.")

class UserCreate(UserBase):
    """
    Schema for creating a new User. Includes the password field.
    """
    password: str = Field(..., min_length=8, description="Secure password for the user, minimum 8 characters.")

class UserUpdate(BaseModel):
    """
    Schema for updating an existing User. All fields are optional.
    """
    username: str | None = Field(default=None, min_length=3, max_length=50, description="Updated username.")
    email: EmailStr | None = Field(default=None, description="Updated valid email address.")
    full_name: str | None = Field(default=None, max_length=100, description="Updated full name.")
    password: str | None = Field(default=None, min_length=8, description="Updated secure password.")

class UserResponse(UserBase):
    """
    Schema for serializing a User object in API responses.
    Excludes sensitive fields like password.
    """
    id: int = Field(..., description="Unique auto-incremented identifier of the user.")

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "username": "johndoe",
                "email": "johndoe@example.com",
                "full_name": "John Doe"
            }
        }
    )
