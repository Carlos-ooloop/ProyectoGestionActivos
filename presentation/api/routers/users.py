from fastapi import APIRouter, Depends
from core.database import get_db
from sqlalchemy.orm import Session
from presentation.api.schemas.user import UserCreate
from application.use_cases.user_cases import CreateUserCase, GetAllUserCase
from infrastructure.repositories.user_repositories import (SQLAlchemyUserRepository)
from presentation.api.schemas.user import UserResponseModel


router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/")
def create_user(new_user:UserCreate,db:Session = Depends(get_db)):
    
    repository = SQLAlchemyUserRepository(db)
    use_case = CreateUserCase(repository)
    user = use_case.execute(username= new_user.username, email=new_user.email,password=new_user.password)
    
    return {"id":user.id,
            "username":user.username,
            "email": user.email}

@router.get("/", response_model=list[UserResponseModel])
def get_all_users(db:Session = Depends(get_db)):
    repository = SQLAlchemyUserRepository(db)
    get_all = GetAllUserCase(repository)
    users = get_all.execute()
    return users