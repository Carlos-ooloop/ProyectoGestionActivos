from core.security import hash_password
from domain.exceptions.user import UserAlreadyExists

class CreateUserCase:
    def __init__(self,repository):
        self.repository = repository
    def execute(self, username:str,email:str,password:str):
        existing_user = self.repository.get_by_email(email)
        if existing_user:
            raise UserAlreadyExists()
        hashed_password = hash_password(password)
        return self.repository.create(username=username,email=email, password=hashed_password)  
    
    
class GetAllUserCase:
    def __init__(self,repository):
        self.repository = repository
    
    def execute(self):
        users = self.repository.get_users()
        return users      