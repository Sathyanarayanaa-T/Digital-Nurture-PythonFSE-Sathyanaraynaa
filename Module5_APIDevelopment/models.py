from sqlalchemy import Column, Integer, String
from Module5_APIDevelopment.database import Base

class User(Base):
    """
    SQLAlchemy Model for the 'users' table.
    
    This model defines the database schema and maps database records
    to Python objects using SQLAlchemy ORM.
    
    Attributes:
        id (int): Auto-incrementing primary key.
        username (str): Unique username for the user. Indexed for fast lookup.
        email (str): Unique email address. Indexed for fast lookup.
        hashed_password (str): The secure, hashed password string.
    """
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)

    def __repr__(self) -> str:
        """
        String representation of the User model.
        Useful for debugging and logging. Excludes the password for security.
        """
        return f"<User(id={self.id}, username='{self.username}', email='{self.email}')>"
