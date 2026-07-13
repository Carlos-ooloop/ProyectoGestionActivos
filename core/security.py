from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
from fastapi import HTTPException
from jose import jwt, JWTError
from passlib.context import CryptContext
from core.database import SessionLocal, get_db
from core.config import settings
from sqlalchemy.orm import Session
from datetime import datetime,timedelta
from infrastructure.data.models.user import User
from domain.exceptions.user import InvalidCredentials,InvalidPassword,NoPermission,UserNotFound

context = CryptContext(schemes=["bcrypt"], deprecated = "auto")

def decrypt_sub_bearer_token(token):
    username = jwt.decode(token,settings.jwt_secret_key,settings.jwt_algorithm).get("sub")
    return username

def hash_password(password:str):
    return context.hash(password)

def verify_password(normal_password:str, hashed_password:str):
    return context.verify(normal_password,hashed_password)

def create_access_token(data:dict):
    crypt = data.copy()
    expiracion = datetime.utcnow() + timedelta(minutes=settings.access_token_expire_minutes)
    crypt.update({"exp":expiracion})
    return jwt.encode(crypt, settings.jwt_secret_key, settings.jwt_algorithm)

def create_refresh_token(data:dict):
    crypt = data.copy()
    expiracion = datetime.utcnow() + timedelta(days=7)
    crypt.update({"exp":expiracion})
    return jwt.encode(crypt, settings.jwt_secret_key, settings.jwt_algorithm)

def crypt_tokens(acces_token, refresh_token):
    return {"ACCESS_TOKEN": jwt.encode(acces_token,settings.jwt_secret_key,settings.jwt_algorithm), "REFRESH_TOKEN":jwt.encode(refresh_token,settings.jwt_secret_key,settings.jwt_algorithm),"TOKEN_TYPE":"BEARER" }

def form_login(form, db):
    user = db.query(User).filter(User.username  == form.username).first()
    if not user:
        UserNotFound()
    if not context.verify(form.password, user.password):
        InvalidPassword()
    access_token=create_access_token({"sub":user.username,"role":user.role})
    refresh_token = create_refresh_token({"sub":user.username,"role":user.role})
    return {"ACCESS_TOKEN": jwt.encode(access_token), "REFRESH_TOKEN":jwt.encode(refresh_token),"TOKEN_TYPE":"BEARER"}

def token_auth(token):
    if not token:
        raise NoPermission()
    try:
        username = jwt.decode(token,settings.jwt_secret_key,settings.jwt_algorithm).get("sub")
        if username == None:
            raise InvalidCredentials()
    except JWTError:
            raise InvalidCredentials()
    return username  

  
    
   