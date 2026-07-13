from fastapi import APIRouter, Depends
from core.database import get_db
from sqlalchemy.orm import Session
from presentation.api.schemas.user import UserCreate
from application.use_cases.user_cases import CreateUserCase, GetAllUserCase,ActUserCase,DeleteUserCase
from infrastructure.repositories.user_repositories import (SQLAlchemyUserRepository)
from presentation.api.schemas.user import UserResponseModel, UserUpdate
from infrastructure.data.models.user import User
from routers.auth import auth_user, admin_required


router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/register")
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

@router.put("/{id}", response_model= UserResponseModel)
def act_user(id:int, act_user: UserUpdate,auth:User = Depends(admin_required), db:Session = Depends(get_db)):
    repository = SQLAlchemyUserRepository(db)
    put_user = ActUserCase(repository)
    user = put_user.execute(id=id,username=act_user.username, email=act_user.email,password=act_user.password)
    return user

@router.delete("/{id}")
def delete_user(id:int,user:User = Depends(admin_required), db:Session= Depends(get_db)):
    repository = SQLAlchemyUserRepository(db)
    delete_case = DeleteUserCase(repository)
    user = delete_case.execute(id)
    return f"User {user.username} successfully deleted"




