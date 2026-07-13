from pydantic import BaseModel,EmailStr
from typing import Optional,Any

class UserCreate(BaseModel):
    username :str
    email : EmailStr
    password:str
    
class UserResponseModel(BaseModel):
    id:int
    username:str
    email : str
    role : str


class UserUpdate(BaseModel):
    username : Optional[str] = None
    email : Optional[str] = None
    password : Optional[str] = None    