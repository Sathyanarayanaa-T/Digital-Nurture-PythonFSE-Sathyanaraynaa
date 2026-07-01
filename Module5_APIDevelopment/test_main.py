from fastapi.testclient import TestClient
from Module5_APIDevelopment.main import app
from Module5_APIDevelopment.routers.users import USERS_DB

client = TestClient(app)

def test_health_check():
    """Test health-check root endpoint returns 200 OK and greeting."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "Hello World" in data["message"]

def test_get_all_users():
    """Test GET /users returns the default set of users."""
    response = client.get("/users/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 2
    # Verify passwords are not included in response
    for user in data:
        assert "password" not in user
        assert "id" in user
        assert "username" in user

def test_get_user_by_id():
    """Test GET /users/{user_id} with valid and invalid IDs."""
    # Valid ID
    response = client.get("/users/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["username"] == "sathya_n"
    
    # Invalid ID
    response = client.get("/users/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "User with ID 999 not found."

def test_create_user_success():
    """Test POST /users/ successfully creates a user and returns 201."""
    payload = {
        "username": "new_user",
        "email": "new_user@example.com",
        "full_name": "New User",
        "password": "securepassword123"
    }
    response = client.post("/users/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "new_user"
    assert data["email"] == "new_user@example.com"
    assert "id" in data
    assert "password" not in data

def test_create_user_duplicate_validation():
    """Test POST /users/ fails with 400 when username or email is already registered."""
    payload = {
        "username": "sathya_n",  # Already exists in USERS_DB
        "email": "another_email@example.com",
        "password": "securepassword123"
    }
    response = client.post("/users/", json=payload)
    assert response.status_code == 400
    assert "Username already registered" in response.json()["detail"]

def test_update_user_success():
    """Test PUT /users/{user_id} successfully updates fields and returns 200."""
    payload = {
        "full_name": "Sathya Narayanan T",
        "email": "sathya.new@example.com"
    }
    response = client.put("/users/1", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["full_name"] == "Sathya Narayanan T"
    assert data["email"] == "sathya.new@example.com"
    assert data["username"] == "sathya_n"  # Unchanged

def test_delete_user_success():
    """Test DELETE /users/{user_id} deletes user and returns 204."""
    # Delete existing user (ID 2)
    response = client.delete("/users/2")
    assert response.status_code == 204
    assert response.content == b""

    # Attempting to fetch deleted user should return 404
    get_response = client.get("/users/2")
    assert get_response.status_code == 404
    
    # Attempting to delete already deleted user should return 404
    del_response = client.delete("/users/2")
    assert del_response.status_code == 404
