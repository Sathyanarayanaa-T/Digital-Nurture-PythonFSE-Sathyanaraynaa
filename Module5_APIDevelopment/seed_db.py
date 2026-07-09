import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from Module5_APIDevelopment.database import SessionLocal
from Module5_APIDevelopment.models import User
from Module5_APIDevelopment.auth import get_password_hash

def seed():
    db = SessionLocal()
    try:
        # Check if users already exist
        if db.query(User).count() == 0:
            print("Seeding default database records...")
            u1 = User(
                username="sathya_n", 
                email="sathya@example.com", 
                hashed_password=get_password_hash("password_123")
            )
            u2 = User(
                username="alice_smith", 
                email="alice@example.com", 
                hashed_password=get_password_hash("password_456")
            )
            db.add(u1)
            db.add(u2)
            db.commit()
            print("Database seeded with sample users.")
        else:
            print("Database already contains records. Seeding skipped.")
    finally:
        db.close()

if __name__ == "__main__":
    seed()
