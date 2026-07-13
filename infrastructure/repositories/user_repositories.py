from domain.repositories.user_repository import (UserRepository)
from infrastructure.data.models.user import User
from fastapi import HTTPException

class SQLAlchemyUserRepository(UserRepository):
    def __init__(self,db):
        self.db = db
    def get_by_email(self, email):
        return (self.db.query(User).filter(User.email == email).first())
    
    def create(self,username,email,hashed_password):
        user = User(username=username,email = email, password=hashed_password )
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user
      
    def comprobate_username(self,comp_username):
        user = self.db.query(User).filter(User.username == comp_username).first()
        return user       
    
    def get_users(self):
        users = self.db.query(User).all()
        return users
    
    def get_by_id(self, id):
        user = self.db.query(User).filter(User.id == id).first()
        return user
    
    def act_user(self, user):
        self.db.commit()
        self.db.refresh(user)
        
    
                