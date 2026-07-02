import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from Module5_APIDevelopment.main import app
from Module5_APIDevelopment.database import Base, get_db
from Module5_APIDevelopment.models import User
from Module5_APIDevelopment.auth import get_password_hash

# Setup SQLite in-memory database for testing.
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_database():
    """
    Fixture that runs before each test to create all tables fresh,
    and drops them afterwards to guarantee complete test isolation.
    """
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

def seed_users():
    """Helper utility to seed initial data for retrieve/update tests."""
    db = TestingSessionLocal()
    u1 = User(id=1, username="sathya_n", email="sathya@example.com", hashed_password=get_password_hash("password_123"))
    u2 = User(id=2, username="alice_smith", email="alice@example.com", hashed_password=get_password_hash("password_456"))
    db.add(u1)
    db.add(u2)
    db.commit()
    db.close()

def get_auth_headers(username: str = "sathya_n", password: str = "password_123") -> dict:
    """Helper utility to login and return Authorization headers with a valid Bearer token."""
    response = client.post(
        "/users/login",
        data={"username": username, "password": password}
    )
    assert response.status_code == 200
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

# ==============================================================================
# Endpoint & Authentication Tests
# ==============================================================================

def test_health_check():
    """Test health-check root endpoint returns 200 OK and greeting."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "Hello World" in data["message"]

def test_login_success():
    """Test login endpoint successfully authenticates and returns access token."""
    seed_users()
    response = client.post(
        "/users/login",
        data={"username": "sathya_n", "password": "password_123"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_login_failure():
    """Test login endpoint fails with 401 when wrong credentials are provided."""
    seed_users()
    response = client.post(
        "/users/login",
        data={"username": "sathya_n", "password": "wrong_password"}
    )
    assert response.status_code == 401
    assert "Incorrect username or password" in response.json()["detail"]

def test_protected_routes_without_token():
    """Test that accessing protected routes without token returns 401 Unauthorized."""
    seed_users()
    
    # GET all users (Protected)
    response = client.get("/users/")
    assert response.status_code == 401
    
    # GET user by id (Protected)
    response = client.get("/users/1")
    assert response.status_code == 401
    
    # PUT update user (Protected)
    response = client.put("/users/1", json={"email": "new@example.com"})
    assert response.status_code == 401
    
    # DELETE user (Protected)
    response = client.delete("/users/1")
    assert response.status_code == 401

def test_protected_routes_with_invalid_token():
    """Test that accessing protected routes with an invalid token returns 401."""
    seed_users()
    headers = {"Authorization": "Bearer invalid_token_here"}
    
    response = client.get("/users/", headers=headers)
    assert response.status_code == 401
    assert "Could not validate credentials" in response.json()["detail"]

def test_get_all_users_authenticated():
    """Test GET /users/ returns users list when authenticated."""
    seed_users()
    headers = get_auth_headers()
    
    response = client.get("/users/", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 2

def test_get_user_by_id_authenticated():
    """Test GET /users/{user_id} when authenticated."""
    seed_users()
    headers = get_auth_headers()
    
    response = client.get("/users/1", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "sathya_n"

def test_create_user_public():
    """Test registration (POST /users/) remains public and successfully registers user."""
    payload = {
        "username": "new_user",
        "email": "new_user@example.com",
        "password": "securepassword123"
    }
    response = client.post("/users/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "new_user"
    assert "id" in data

def test_update_user_authenticated():
    """Test PUT /users/{user_id} successfully updates user when authenticated."""
    seed_users()
    headers = get_auth_headers()
    
    payload = {"email": "sathya.new@example.com"}
    response = client.put("/users/1", json=payload, headers=headers)
    assert response.status_code == 200
    assert response.json()["email"] == "sathya.new@example.com"

def test_delete_user_authenticated():
    """Test DELETE /users/{user_id} successfully deletes user when authenticated."""
    seed_users()
    headers = get_auth_headers()
    
    response = client.delete("/users/2", headers=headers)
    assert response.status_code == 204
    
    # Verify the user is indeed deleted (should return 404 now)
    get_response = client.get("/users/2", headers=headers)
    assert get_response.status_code == 404
