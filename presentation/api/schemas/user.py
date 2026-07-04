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
    