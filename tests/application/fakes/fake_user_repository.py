from domain.entities.user import User


class FakeUserRepository:
    def __init__(self):
      self.users = []
      self.next_id = 1
    def get_by_email(self,email):
        for user in self.users:
            if user.email == email:
             return user  
        return None
    def create(self,username,password,email,is_active:bool|None=None, role:str|None=None):
        user = User(username = username,password = password, email = email, is_active=is_active, role=role)
        user.id = self.next_id
        self.next_id += 1
        self.users.append(user)
        return user 
    def get_by_id(self,id):
        for user in self.users:
            if user.id == id:
                return user
        return None   
    def act_user(self,user):
        pass 
    def comprobate_username(self,username):
        for user in self.users:
            if user.username == username:
             return user 
        return None