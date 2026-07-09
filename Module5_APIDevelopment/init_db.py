import os
import sys

# Add root folder to sys.path so we can import modules correctly
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from Module5_APIDevelopment.database import Base, engine
# Import models to ensure they are registered on the Base metadata
import Module5_APIDevelopment.models

def init_database():
    print("Initializing database schemas...")
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully.")

if __name__ == "__main__":
    init_database()
