from fastapi import APIRouter,HTTPException,Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from domain.exceptions.user import UserAlreadyExists,UserNotFound,InvalidCredentials,InvalidPassword,NoPermission
from application.use_cases.auth_user import AuthUserCase
from application.use_cases.login_user import UserLoginCase
from infrastructure.repositories.user_repositories import SQLAlchemyUserRepository
from sqlalchemy.orm import Session
from core.database import get_db
from infrastructure.data.models.user import User
from presentation.api.schemas.user import UserResponseModel



router = APIRouter()
oauth = OAuth2PasswordBearer(tokenUrl="/login")

@router.post("/login")
def log_user(form:OAuth2PasswordRequestForm = Depends(),db:Session=Depends(get_db)):
    
    repository = SQLAlchemyUserRepository(db)
    log_case = UserLoginCase(repository)
    try:
       log = log_case.execute(form)
    except UserNotFound:
        raise HTTPException(status_code=404, detail="USER NOT FOUND")
    except InvalidPassword:
        raise HTTPException(status_code=401, detail="INCORRECT PASSWORD")
    return log

@router.post("/login/auth")
def auth_user(token: str = Depends(oauth), db:Session = Depends(get_db)):
    
    repository = SQLAlchemyUserRepository(db)
    auth_case = AuthUserCase(repository)
    
    try:
       user = auth_case.execute(token)
    except NoPermission:
        raise HTTPException(status_code=403, detail="YOU MUST BE AUTHENTIFIED TO GET ACCESS TO THIS RESOURCES")
    except  InvalidCredentials:
        raise HTTPException(status_code=401, detail="THIS CREDENTIALS HAS NO VALUE")
    except UserNotFound:
        raise HTTPException(status_code=404, detail="USER NOT FOUND")
    
    return user  


@router.get("/login/me", response_model=UserResponseModel)
def me(user:User = Depends(auth_user), db:Session = Depends(get_db)):
    
    repository = SQLAlchemyUserRepository(db)
    log_me = UserLoginCase(repository)
    try:
        user = log_me.execute(user)
    except UserNotFound:
        raise HTTPException(status_code=404, detail="USER NOT FOUND") 
    return user

def admin_required(user:User = Depends(auth_user), db:Session = Depends(get_db)):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="You must be admin to get access to this resources")
    return user

