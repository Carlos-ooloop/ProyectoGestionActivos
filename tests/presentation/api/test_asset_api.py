from fastapi.testclient import TestClient
from main import app
from tests.helpers.auth_helpers import get_admin_token

client = TestClient(app)


def test_create_asset():
    
    token = get_admin_token(client)
    response = client.post("/assets/register",headers={"Authorization":f"Bearer {token}"},json={
         "name" : "Sicilian Dragon",
        "description" : "Portatil con bateria capaz de trasladarse",
        "serial_number" : "LAP-2456",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 14,
        "purchase_price" : 299.99,
        "model_id" : 5
                }
                )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Sicilian Dragon"
    
    
    
def test_create_asset_failed_by_asset_already_exists():
    
    token = get_admin_token(client)
    client.post("/assets/register",headers={"Authorization":f"Bearer {token}"},json={
         "name" : "Sicilian Dragon",
        "description" : "Portatil con bateria capaz de trasladarse",
        "serial_number" : "LAP-2456",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 14,
        "purchase_price" : 299.99,
        "model_id" : 5
                }
                )
    
    response = client.post("/assets/register",headers={"Authorization":f"Bearer {token}"},json={
         "name" : "Sicilian Dragon",
        "description" : "Portatil con bateria capaz de trasladarse",
        "serial_number" : "LAP-2456",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 14,
        "purchase_price" : 299.99,
        "model_id" : 5
                }
                )
    assert response.status_code == 400




def test_create_asset_failed_by_location_id():
    
    token = get_admin_token(client)
    response = client.post("/assets/register",headers={"Authorization":f"Bearer {token}"},json={
         "name" : "Sicilian Dragon",
        "description" : "Portatil con bateria capaz de trasladarse",
        "serial_number" : "LAP-2455",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 120,
        "purchase_price" : 299.99,
        "model_id" : 5
                }
                )
    assert response.status_code == 404
    
    

def test_create_asset_failed_by_model_id():
    
    token = get_admin_token(client)
    response = client.post("/assets/register",headers={"Authorization":f"Bearer {token}"},json={
         "name" : "Sicilian Dragon",
        "description" : "Portatil con bateria capaz de trasladarse",
        "serial_number" : "LAP-2450",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 14,
        "purchase_price" : 299.99,
        "model_id" : 60
                }
                )
    assert response.status_code == 404
    
    

def test_create_asset_failed_by_asset_type_id():
    
    token = get_admin_token(client)
    response = client.post("/assets/register",headers={"Authorization":f"Bearer {token}"},json={
         "name" : "Sicilian Dragon",
        "description" : "Portatil con bateria capaz de trasladarse",
        "serial_number" : "LAP-2457",
        "asset_type" : 100,
        "assigned_to" : 1,
        "location" : 14,
        "purchase_price" : 299.99,
        "model_id" : 5
                }
                )
    assert response.status_code == 404  
    
    
def test_patch_asset():
    
    token = get_admin_token(client) 
    
    response= client.post("/assets/register",headers={"Authorization":f"Bearer {token}"},  json={
         "name" : "Sicilian Dragon",
        "description" : "Portatil con bateria capaz de trasladarse",
        "serial_number" : "LAP-1",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 14,
        "purchase_price" : 299.99,
        "model_id" : 5
                })
    asset_id = int(response.json()["id"])
    
    response = client.patch(f"/assets/{asset_id}",headers={"Authorization":f"Bearer {token}"},json={
         "name" : "Kaminari",
        "description" : "Bebito",
        "serial_number" : "LAP-5",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 11,
        "purchase_price" : 299.99,
        "model_id" : 5
                }
                )
    assert response.status_code == 200  
    
    

def test_patch_asset_failed_by_asset_not_found():
    
    token = get_admin_token(client) 
    
    response= client.post("/assets/register",headers={"Authorization":f"Bearer {token}"},  json={
         "name" : "Sicilian Dragon",
        "description" : "Portatil con bateria capaz de trasladarse",
        "serial_number" : "LAP-1",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 14,
        "purchase_price" : 299.99,
        "model_id" : 5
                })
    asset_id = int(response.json()["id"])
    
    response = client.patch(f"/assets/{99}",headers={"Authorization":f"Bearer {token}"},json={
         "name" : "Kaminari",
        "description" : "Bebito",
        "serial_number" : "LAP-5",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 11,
        "purchase_price" : 299.99,
        "model_id" : 5
                }
                )
    assert response.status_code == 404  
    
    
def test_patch_asset_failed_by_location_not_found():
    
    token = get_admin_token(client) 
    
    response= client.post("/assets/register",headers={"Authorization":f"Bearer {token}"},  json={
         "name" : "Sicilian Dragon",
        "description" : "Portatil con bateria capaz de trasladarse",
        "serial_number" : "LAP-789798",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 14,
        "purchase_price" : 299.99,
        "model_id" : 5
                })
    asset_id = int(response.json()["id"])
    
    response = client.patch(f"/assets/{asset_id}",headers={"Authorization":f"Bearer {token}"},json={
         "name" : "Kaminari",
        "description" : "Bebito",
        "serial_number" : None,
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 100,
        "purchase_price" : 299.99,
        "model_id" : 5
                }
                )
    assert response.status_code == 404  
    
    
    
       
def test_patch_asset_failed_by_status_not_found():
    
    token = get_admin_token(client) 
    
    response= client.post("/assets/register",headers={"Authorization":f"Bearer {token}"},  json={
         "name" : "Sicilian Dragon",
        "description" : "Portatil con bateria capaz de trasladarse",
        "serial_number" : "LAP-777",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 14,
        "purchase_price" : 299.99,
        "model_id" : 5
                })
    asset_id = int(response.json()["id"])
    
    response = client.patch(f"/assets/{asset_id}",headers={"Authorization":f"Bearer {token}"},json={
         "name" : "Kaminari",
        "description" : "Bebito",
        "serial_number" : None,
        "asset_type" : 1,
        "assigned_to" : 1,
        "status": 100,
        "location" : 1,
        "purchase_price" : 299.99,
        "model_id" : 5
                }
                )
    assert response.status_code == 404      
    
    
    
def test_patch_asset_failed_by_model_not_found():
    
    token = get_admin_token(client) 
    
    response= client.post("/assets/register",headers={"Authorization":f"Bearer {token}"},  json={
         "name" : "Sicilian Dragon",
        "description" : "Portatil con bateria capaz de trasladarse",
        "serial_number" : "LAP-888",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 14,
        "purchase_price" : 299.99,
        "model_id" : 5
                })
    asset_id = int(response.json()["id"])
    
    response = client.patch(f"/assets/{asset_id}",headers={"Authorization":f"Bearer {token}"},json={
         "name" : "Kaminari",
        "description" : "Bebito",
        "serial_number" : None,
        "asset_type" : 1,
        "assigned_to" : 1,
        "status": None,
        "location" : 1,
        "purchase_price" : 299.99,
        "model_id" : 100
                }
                )
    assert response.status_code == 404   
    
    
    
def test_patch_asset_failed_by_asset_type_not_found():
    
    token = get_admin_token(client) 
    
    response= client.post("/assets/register",headers={"Authorization":f"Bearer {token}"},  json={
         "name" : "Sicilian Dragon",
        "description" : "Portatil con bateria capaz de trasladarse",
        "serial_number" : "LAP-999",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 14,
        "purchase_price" : 299.99,
        "model_id" : 5
                })
    asset_id = int(response.json()["id"])
    
    response = client.patch(f"/assets/{asset_id}",headers={"Authorization":f"Bearer {token}"},json={
         "name" : "Kaminari",
        "description" : "Bebito",
        "serial_number" : None,
        "asset_type" : 999,
        "assigned_to" : 1,
        "status": None,
        "location" : 1,
        "purchase_price" : 299.99,
        "model_id" : 5
                }
                )
    assert response.status_code == 404  
    
    
    
def test_patch_asset_failed_by_asset_already_exists():
    
    token = get_admin_token(client) 
    
    response_1= client.post("/assets/register",headers={"Authorization":f"Bearer {token}"},  json={
         "name" : "Sicilian Dragon",
        "description" : "Portatil con bateria capaz de trasladarse",
        "serial_number" : "LAP-999",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 14,
        "purchase_price" : 299.99,
        "model_id" : 5
                })
    
    response= client.post("/assets/register",headers={"Authorization":f"Bearer {token}"},  json={
         "name" : "Sicilian Dragon",
        "description" : "Portatil con bateria capaz de trasladarse",
        "serial_number" : "LAP-1000",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 14,
        "purchase_price" : 299.99,
        "model_id" : 5
                })
    asset_id = int(response.json()["id"])
    
    response = client.patch(f"/assets/{asset_id}",headers={"Authorization":f"Bearer {token}"},json={
         "name" : "Kaminari",
        "description" : "Bebito",
        "serial_number" : "LAP-1000",
        "asset_type" : 5,
        "assigned_to" : 1,
        "status": None,
        "location" : 1,
        "purchase_price" : 299.99,
        "model_id" : 5
                }
                )
    assert response.status_code == 400                              
                
                
def test_put_asset_active_and_inactive():
        
    token = get_admin_token(client) 
    
    response= client.post("/assets/register",headers={"Authorization":f"Bearer {token}"},  json={
         "name" : "Sicilian Dragon",
        "description" : "Portatil con bateria capaz de trasladarse",
        "serial_number" : "LAP-9999",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 14,
        "purchase_price" : 299.99,
        "model_id" : 5
                })
    
    asset_id = response.json()["id"]
    
    response = client.delete(f"/assets/{asset_id}",headers={"Authorization":f"Bearer {token}"}) 
    
    response = client.put(f"/assets/active/{asset_id}", headers={"Authorization":f"Bearer {token}"})     
    
    
    assert response.status_code == 200   
    
    
                
def test_put_asset_delete_failed_by_asset_not_found():
        
    token = get_admin_token(client) 
    
    response= client.post("/assets/register",headers={"Authorization":f"Bearer {token}"},  json={
         "name" : "Sicilian Dragon",
        "description" : "Portatil con bateria capaz de trasladarse",
        "serial_number" : "LAP-9787989998",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 14,
        "purchase_price" : 299.99,
        "model_id" : 5
                })

    
    response = client.delete(f"/assets/{99}",headers={"Authorization":f"Bearer {token}"}) 
      
    assert response.status_code == 404
    
def test_put_asset_delete_failed_by_asset_already_inactive():
        
    token = get_admin_token(client) 
    
    response= client.post("/assets/register",headers={"Authorization":f"Bearer {token}"},  json={
         "name" : "Sicilian Dragon",
        "description" : "Portatil con bateria capaz de trasladarse",
        "serial_number" : "LAP-919321398",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 14,
        "purchase_price" : 299.99,
        "model_id" : 5
                })
    
    

    asset_id = response.json()["id"]
    
        
    response = client.patch(f"/assets/{asset_id}",headers={"Authorization":f"Bearer {token}"},json={"status":2}) 
    response = client.delete(f"/assets/{asset_id}",headers={"Authorization":f"Bearer {token}"}) 
      
    assert response.status_code == 401   
    
    
    
def test_put_asset_activate_failed_by_asset_not_found():
        
    token = get_admin_token(client) 
    
    response= client.post("/assets/register",headers={"Authorization":f"Bearer {token}"},  json={
         "name" : "Sicilian Dragon",
        "description" : "Portatil con bateria capaz de trasladarse",
        "serial_number" : "LAP-9199812",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 14,
        "purchase_price" : 299.99,
        "model_id" : 5
                })
    
    

    asset_id = response.json()["id"]

    response = client.put(f"/assets/active/{99}",headers={"Authorization":f"Bearer {token}"}) 
      
    assert response.status_code == 404 
    
    
def test_put_asset_activate_failed_by_asset_already_active():
        
    token = get_admin_token(client) 
    
    response= client.post("/assets/register",headers={"Authorization":f"Bearer {token}"},  json={
         "name" : "Sicilian Dragon",
        "description" : "Portatil con bateria capaz de trasladarse",
        "serial_number" : "LAP-9199899",
        "asset_type" : 1,
        "assigned_to" : 1,
        "location" : 14,
        "purchase_price" : 299.99,
        "model_id" : 5
                })
    
    

    asset_id = response.json()["id"]
    
        
    response = client.put(f"/assets/active/{asset_id}",headers={"Authorization":f"Bearer {token}"}) 
      
    assert response.status_code == 401     
            