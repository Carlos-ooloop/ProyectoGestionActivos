from application.use_cases.user_cases import CreateUserCase, ActUserCase,DeleteUserCase,MakeAdminCase,RemoveAdminCase
from tests.application.fakes.fake_user_repository import FakeUserRepository
import pytest
from domain.entities.user import User
from domain.exceptions.user import UserAlreadyExists,UserNotFound
from datetime import datetime,timezone

def test_create_user_success():
    
    repository = FakeUserRepository()
    
    use_case = CreateUserCase(repository)
    
    user = use_case.execute(username="carlos", email="carlos@gmail.com", password="1234")
    
    assert user.username == "carlos"
    assert user.email == "carlos@gmail.com"
    assert len(repository.users) == 1
    
def test_create_user_failed_by_email():
    
    repository_fake = FakeUserRepository()
    
    repository_fake.create(username="carlos", password="1234",email="carlos@gmail.com")
    
    use_case = CreateUserCase(repository_fake)
    
    with pytest.raises(UserAlreadyExists):
        use_case.execute(username="pedro", password="1234",email="carlos@gmail.com")  
        
def test_act_user_case_success():
            
      repository_fake = FakeUserRepository()
      
      repository_fake.create(username="carlos_test", password="1234", email="carlosa@gmail.com")
      
      use_case = ActUserCase(repository_fake)
      
      updated = use_case.execute(id=1,username="carlos_act", password=None,email=None)
      
      assert updated.id == 1
      assert updated.username == "carlos_act"  
      
def test_act_user_case_unsuccessfully_by_User_not_found():
       
      repository_fake = FakeUserRepository()
      
      repository_fake.create(username="carlos_test", password="1234", email="carlosa@gmail.com")
      
      use_case = ActUserCase(repository_fake)
      with pytest.raises(UserNotFound):
       use_case.execute(id=3,username="carlos_act", password=None,email=None)
          
def test_delete_user_case_successfully():
      
      repository_fake = FakeUserRepository()
      
      repository_fake.create(username="carlos_test", password="1234", email="carlosa@gmail.com")
      
      use_case = DeleteUserCase(repository_fake)
      
      deleted = use_case.execute(id=1)        
      
      assert deleted.id == 1
      assert deleted.is_active == False  
      
def test_delete_user_case_unsuccessfully_by_user_not_found():
      repository_fake = FakeUserRepository()
      
      repository_fake.create(username="carlos_test", password="1234", email="carlosa@gmail.com")
      
      use_case = DeleteUserCase(repository_fake)
      
      with pytest.raises(UserNotFound):
          use_case.execute(id=10)
          
          
def test_delete_user_case_unsuccessfully_by_value_error():
    
      repository_fake = FakeUserRepository()
      
      repository_fake.create(username="carlos_test", password="1234", email="carlosa@gmail.com",is_active = False)
      
      use_case = DeleteUserCase(repository_fake)
      
      with pytest.raises(ValueError):
          use_case.execute(id=1)    
          
def test_make_admin_user_case_successfully():                
      repository_fake = FakeUserRepository()
      
      repository_fake.create(username="carlos_test", password="1234", email="carlosa@gmail.com")
      
      use_case = MakeAdminCase(repository_fake)
      
      promoved = use_case.execute(id=1)        
      
      assert promoved.id == 1
      assert promoved.role == "admin"  
      
def test_make_admin_user_case_unsuccessfully_by_value_error():
    
      repository_fake = FakeUserRepository()
      
      repository_fake.create(username="carlos_test", password="1234", email="carlosa@gmail.com",role =  "admin")
      
      use_case = MakeAdminCase(repository_fake)
      
      with pytest.raises(ValueError):
          use_case.execute(id=1) 
          
def test_make_admin_user_case_unsuccessfully_by_user_not_found_error():
    
      repository_fake = FakeUserRepository()
      
      repository_fake.create(username="carlos_test", password="1234", email="carlosa@gmail.com")
      
      use_case = MakeAdminCase(repository_fake)
      
      with pytest.raises(UserNotFound):
          use_case.execute(id=10)   
          
def test_remove_admin_user_case_successfully():                
      repository_fake = FakeUserRepository()
      
      user =repository_fake.create(username="carlos_test", password="1234", email="carlosa@gmail.com",role="admin")
    
      use_case = RemoveAdminCase(repository_fake)
      
      removed = use_case.execute(id=1)        
      
      assert removed.id == 1
      assert removed.role == "Employee"  
      
def test_remove_admin_user_case_unsuccessfully_by_value_error():
    
      repository_fake = FakeUserRepository()
      
      user = repository_fake.create(username="carlos_test", password="1234", email="carlosa@gmail.com",role ="Employee")
     
      use_case = RemoveAdminCase(repository_fake)
      
      with pytest.raises(ValueError):
          use_case.execute(id=1)

def test_remove_admin_user_case_unsuccessfully_by_user_not_found_error():
    
      repository_fake = FakeUserRepository()
      
      repository_fake.create(username="carlos_test", password="1234", email="carlosa@gmail.com",role="admin")
      
      use_case = RemoveAdminCase(repository_fake)
      
      with pytest.raises(UserNotFound):
          use_case.execute(id=10)                                         