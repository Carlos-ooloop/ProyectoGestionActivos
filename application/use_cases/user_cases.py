from core.security import hash_password
from domain.exceptions.user import UserAlreadyExists,UserNotFound
from datetime import datetime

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
    
class ActUserCase:
    def __init__(self,repository):
        self.repository = repository
    def execute(self,username:str, email:str, password:str,id:int):
        existing_user = self.repository.get_by_id(id)
        if not existing_user:
               UserNotFound()
        if username is not None:
            existing_user.username = username
        if email is not None:
            existing_user.email = email
        if password is not None:
            existing_user.password = password    
        self.repository.act_user(existing_user)             
        return existing_user
    
class DeleteUserCase:
    def __init__(self,repository):
        self.repository = repository
    
    def execute(self, id:int):
        user = self.repository.get_by_id(id)
        if not user:
            UserNotFound()
        if user.is_active == False:
            ValueError()   
        user.is_active = False
        user.deleted_at = datetime.utcnow() 
        return user   
    
    