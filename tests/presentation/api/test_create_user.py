from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_user():
    response = client.post("/users/register", json={"username": "carlos", "email":"carlosa@gmail.com", "password": "1234"})
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "carlos"
    assert data["email"] == "carlosa@gmail.com"

    