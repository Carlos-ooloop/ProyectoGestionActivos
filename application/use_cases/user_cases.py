from core.security import hash_password
from domain.exceptions.user import UserAlreadyExists,UserNotFound
from datetime import datetime,timezone

class CreateUserCase:
    def __init__(self,repository):
        self.repository = repository
    def execute(self, username:str,email:str,password:str):
        existing_user = self.repository.get_by_email(email)
        if existing_user:
            raise UserAlreadyExists()
        hashed_password_user = hash_password(password)
        return self.repository.create(username=username,email=email, hashed_password=hashed_password_user)  
    
    
class GetAllUserCase:
    def __init__(self,repository):
        self.repository = repository
    
    def execute(self):
        users = self.repository.get_users()
        return users      
    
class ActUserCase:
    def __init__(self,repository):
        self.repository = repository
    def execute(self,username:str | None, email:str|None, password:str|None,id:int):
        existing_user = self.repository.get_by_id(id)
        if not existing_user:
             raise  UserNotFound()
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
           raise UserNotFound()
        if user.is_active == False:
           raise ValueError()   
        user.is_active = False
        user.deleted_at = datetime.now(timezone.utc) 
        self.repository.act_user(user)
        return user   
    
class MakeAdminCase:
    def __init__(self,repository):
        self.repository = repository    
    
    def execute(self,id):
        existing_user = self.repository.get_by_id(id)
        if not existing_user:
           raise UserNotFound()
        if existing_user.role == "admin":
            raise ValueError()     
        existing_user.role = "admin"
        self.repository.act_user(existing_user)
        
        return existing_user   
    
class RemoveAdminCase:
     def __init__(self,repository):
        self.repository = repository    
    
     def execute(self,id):
        existing_user = self.repository.get_by_id(id)
        if not existing_user:
           raise UserNotFound()
        if existing_user.role != "admin":
           raise ValueError()     
        existing_user.role = "Employee"
        self.repository.act_user(existing_user)
        
        return existing_user            