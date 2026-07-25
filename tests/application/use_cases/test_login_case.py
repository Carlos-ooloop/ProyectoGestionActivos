from application.use_cases.login_user import UserLoginCase
from tests.application.fakes.fake_user_repository import FakeUserRepository
import pytest
from domain.entities.form_request import FormRequest
from domain.exceptions.user import InvalidCredentials,InvalidPassword,UserAlreadyExists,UserNotFound
from core.security import verify_password, hash_password

def test_login_user_success():
    
    repository_fake = FakeUserRepository()

    
    repository_fake.create(username="carlos", password=hash_password("1234"),email="carlos@gmail.com")
    
    use_case = UserLoginCase(repository_fake)
    
    form = FormRequest(username= "carlos", password="1234")
    
    token = use_case.execute(form)
    
    assert token["ACCESS_TOKEN"]
    assert token["REFRESH_TOKEN"]
    
    
    
def test_login_user_unsuccessfully_by_user_not_found():
    
    repository_fake = FakeUserRepository()

    
    repository_fake.create(username="carlos", password=hash_password("1234"),email="carlos@gmail.com")
    
    use_case = UserLoginCase(repository_fake)
    
    form = FormRequest(username= "carlosa", password="1234")
    with pytest.raises(UserNotFound):
      use_case.execute(form)
    
def test_login_user_unsuccessfully_by_invalid_password():
    
    repository_fake = FakeUserRepository()

    
    repository_fake.create(username="carlos", password=hash_password("1234"),email="carlos@gmail.com")
    
    use_case = UserLoginCase(repository_fake)
    
    form = FormRequest(username= "carlos", password="12345")
    with pytest.raises(InvalidPassword):
      use_case.execute(form)    
   