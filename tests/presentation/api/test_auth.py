from fastapi.testclient import TestClient
from main import app
from tests.helpers.auth_helpers import get_admin_token
client = TestClient(app)


def test_user_correct_login():
    
    response = client.post("/login",data={"username":"admin_test","password":"1234"})
    
    assert response.status_code == 200
    
    body = response.json()
    
    assert "ACCESS_TOKEN" in body
    assert "REFRESH_TOKEN" in body
    assert body["TOKEN_TYPE"] == "BEARER"
    
def test_user_not_found_by_username():
    
    response = client.post("/login",data={"username":"admin","password":"1234"})
    
    assert response.status_code == 404
    
    
def test_user_incorrect_password():
    
    response = client.post("/login",data={"username":"admin_test","password":"incorrect"})
    
    assert response.status_code == 401  
    
    
def test_user_auth():
    token = get_admin_token(client)
    
    response = client.post("/login/auth", headers={"Authorization":f"Bearer {token}"})
    
    assert response.status_code == 200   
    
    
def test_user_unauth_no_token():
    
    response = client.post("/login/auth", headers={"Authorization":"Bearer "})
    
    assert response.status_code == 403        

def test_user_unauth_invalid_credentials():
    
    response = client.post("/login/auth")
    
    assert response.status_code == 401         