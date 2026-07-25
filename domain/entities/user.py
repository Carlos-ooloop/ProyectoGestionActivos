from datetime import datetime
class User:
    def __init__(self,username,password,email,role = "Employee", id:int| None = None, is_active:bool|None=None, deleted_at: datetime |None = None ):
        self.username = username
        self.password = password
        self.email = email
        self.role = role
        self.id = id
        self.is_active = is_active
        self.deleted_at = deleted_at 