from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def get_admin_token(test:TestClient):
    response = client.post("/login", data = {"username":"admin_test", 
                                             "password":"1234"})
    
    assert response.status_code == 200
    return response.json()["ACCESS_TOKEN"]

