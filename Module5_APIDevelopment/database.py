import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Database connection URL.
# By default, we connect to local PostgreSQL 'college_db_orm' using psycopg2 driver.
# This URL can be overridden by setting the DATABASE_URL environment variable.
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2:///college_db_orm")

# Create the SQLAlchemy engine.
# We configure connection pooling:
# - pool_size: The number of connections to keep open inside the connection pool (default: 5)
# - max_overflow: The number of connections to allow in addition to pool_size during peak loads (default: 10)
# - pool_pre_ping: Checks connection liveness before checking it out, preventing stale connection errors
engine = create_engine(
    DATABASE_URL,
    pool_size=5,
    max_overflow=10,
    pool_pre_ping=True,
    echo=False  # Set to True if SQL query logging is needed during debugging
)

# Create a thread-local session factory.
# autocommit=False ensures transactions must be explicitly committed (commit()).
# autoflush=False prevents automatic queries to database before manual flush/commit.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Declarative base class for our models.
# All ORM models will inherit from this Base class to be registered with the metadata.
Base = declarative_base()

def get_db():
    """
    Dependency generator function that yields a database session.
    
    This function handles:
    1. Creating a new SQLAlchemy SessionLocal for a request.
    2. Yielding the session to the FastAPI route handler.
    3. Ensuring the session is closed after the request completes,
       returning the connection back to the connection pool.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
