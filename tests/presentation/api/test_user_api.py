from fastapi.testclient import TestClient
from main import app
from tests.helpers.auth_helpers import get_admin_token


client = TestClient(app)



def test_admin_login():
    token = get_admin_token(client)
    print (token)
    assert token is not None

def test_create_user():
    response = client.post("/users/register", json={
        "username": "carlos", 
        "email":"carlosa@gmail.com", 
        "password": "1234"})
    
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "carlos"
    assert data["email"] == "carlosa@gmail.com"

def test_create_existing_user():
    client.post("/users/register", json= {
        "username":"pedro",
        "email":"pedro@gmail.com",
        "password": "1234"
        }
        )
    response = client.post("/users/register", json= {
        "username":"pedro",
        "email":"pedro@gmail.com",
        "password": "1234"
        }
        )
    assert response.status_code == 400
    
def test_act_existing_user():
   
   token = get_admin_token(client)
   response = client.post("/users/register", json={
       "username": "carlostest", 
       "email":"carlostest@gmail.com", 
       "password": "1234"})
   
   user_id = int(response.json()["id"])
   response = client.put(f"/users/{user_id}",headers={"Authorization":f"Bearer {token}"}, json={
       "username": "carlosa1234"}) 
   assert response.status_code == 200
   
def test_act_unexisting_user():
    token = get_admin_token(client)
    response = client.put(f"/users/{99999}",headers={"Authorization":f"Bearer {token}"}, json={
       "username": "car1234"}) 
    assert response.status_code == 404
    
def test_delete_user():
   token = get_admin_token(client) 
   response = client.post("/users/register", json={
       "username": "carlosdelete", 
       "email":"carlosdelete@gmail.com", 
       "password": "1234"})
   user_id = response.json()["id"]
   response = client.delete(f"/users/{user_id}",headers={"Authorization":f"Bearer {token}"}) 
   assert response.status_code == 200 
   
   
def test_delete_user_not_found():
    
   token = get_admin_token(client) 
   response = client.delete(f"/users/{100000}",headers={"Authorization":f"Bearer {token}"}) 
   assert response.status_code == 404 
   
def test_delete_user_already_inactive():
   token = get_admin_token(client) 
   response = client.delete(f"/users/{6}",headers={"Authorization":f"Bearer {token}"}) 
   assert response.status_code == 401 
   


def test_make_admin_existing_user():
   
   token = get_admin_token(client)
   response = client.post("/users/register", json={
       "username": "carlosadmin", 
       "email":"carlosadmin@gmail.com", 
       "password": "1234"})
   
   user_id = int(response.json()["id"])
   response = client.patch(f"/users/make-admin/{user_id}",headers={"Authorization":f"Bearer {token}"}) 
   assert response.status_code == 200   
   
def test_make_admin_unexisting_user():
   
   token = get_admin_token(client)
   response = client.patch(f"/users/make-admin/{99999}",headers={"Authorization":f"Bearer {token}"}) 
   assert response.status_code == 404   
   
   
def test_make_admin_already_an_admin():
   
   token = get_admin_token(client)
   response = client.patch(f"/users/make-admin/{7}",headers={"Authorization":f"Bearer {token}"}) 
   assert response.status_code == 400    
   
def test_remove_admin():   
   token = get_admin_token(client)
   response = client.patch(f"/users/remove-admin/{7}",headers={"Authorization":f"Bearer {token}"}) 
   assert response.status_code == 200
   
def test_remove_admin_user_not_found():   
   token = get_admin_token(client)
   response = client.patch(f"/users/remove-admin/{9999}",headers={"Authorization":f"Bearer {token}"}) 
   assert response.status_code == 404  
   
def test_remove_admin_user_is_not_admin():   
   token = get_admin_token(client)
   response = client.patch(f"/users/remove-admin/{2}",headers={"Authorization":f"Bearer {token}"}) 
   assert response.status_code == 400   