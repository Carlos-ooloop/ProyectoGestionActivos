from application.use_cases.login_user import UserLoginCase
from tests.application.fakes.fake_user_repository import FakeUserRepository
import pytest
from domain.entities.form_request import FormRequest
from domain.exceptions.user import InvalidCredentials,InvalidPassword,UserAlreadyExists,UserNotFound,NoPermission
from core.security import verify_password, hash_password,create_access_token,crypt_tokens,create_refresh_token
from datetime import datetime, timezone
from application.use_cases.auth_user import AuthUserCase


access_token = create_access_token({"sub":"carlos","role":"Employee"})
access_token_empty_name = create_access_token({"sub":None,"role":"Employee"})
access_token_empty = None


def test_auth_successfully():
    
    
    repository_fake = FakeUserRepository()
    
    repository_fake.create(username="carlos", password=hash_password("1234"),email="carlos@gmail.com", role="Employee")
    
    use_case = AuthUserCase(repository_fake)
    
    user = use_case.execute(access_token)
    
    assert user.username == "carlos"
    assert user.role == "Employee"
    
    
def test_auth_unsuccessfully_by_no_permission():
    
    
    repository_fake = FakeUserRepository()
    
    repository_fake.create(username="carlos", password=hash_password("1234"),email="carlos@gmail.com", role="Employee")
    
    use_case = AuthUserCase(repository_fake)
    with pytest.raises(NoPermission):
     use_case.execute(access_token_empty)
     
def test_auth_unsuccessfully_by_user_not_found():
    
    
    repository_fake = FakeUserRepository()
    
    repository_fake.create(username="carlito", password=hash_password("1234"),email="carlos@gmail.com", role="Employee")
    
    use_case = AuthUserCase(repository_fake)
    with pytest.raises(UserNotFound):
     use_case.execute(access_token)     
       
     
def test_auth_unsuccessfully_by_invalid_credentials():
    
    
    repository_fake = FakeUserRepository()
    
    repository_fake.create(username="carlito", password=hash_password("1234"),email="carlos@gmail.com", role="Employee")
    
    use_case = AuthUserCase(repository_fake)
    with pytest.raises(InvalidCredentials):
     use_case.execute(access_token_empty_name)         