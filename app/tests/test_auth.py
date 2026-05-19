import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.core.config import settings

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_get_me_unauthorized():
    response = client.get(f"{settings.API_V1_STR}/auth/me")
    assert response.status_code in [401, 403]
    assert response.json()["detail"] == "Not authenticated"

def test_signup_validation_error():
    # Missing password should trigger a 422 Unprocessable Entity
    response = client.post(
        f"{settings.API_V1_STR}/auth/signup", 
        json={"email": "test@example.com"}
    )
    assert response.status_code == 422
    
def test_login_validation_error():
    # Invalid email format
    response = client.post(
        f"{settings.API_V1_STR}/auth/login", 
        json={"email": "not-an-email", "password": "password123"}
    )
    assert response.status_code == 422
