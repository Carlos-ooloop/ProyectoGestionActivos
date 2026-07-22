from fastapi import APIRouter, Depends,HTTPException
from core.database import get_db
from sqlalchemy.orm import Session
from presentation.api.schemas.user import UserCreate
from application.use_cases.user_cases import CreateUserCase, GetAllUserCase,ActUserCase,DeleteUserCase,MakeAdminCase,RemoveAdminCase
from infrastructure.repositories.user_repositories import (SQLAlchemyUserRepository)
from presentation.api.schemas.user import UserResponseModel, UserUpdate
from infrastructure.data.models.user import User
from presentation.api.routers.auth import auth_user, admin_required
from domain.exceptions.user import UserNotFound,UserAlreadyExists


router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/register")
def create_user(new_user:UserCreate,db:Session = Depends(get_db)):
    
    repository = SQLAlchemyUserRepository(db)
    use_case = CreateUserCase(repository)
    try:
      user = use_case.execute(username= new_user.username, email=new_user.email,password=new_user.password)
    except UserAlreadyExists:
        raise HTTPException(status_code=400, detail="USER ALREADY EXISTS")  
    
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
    try:
     user = put_user.execute(id=id,username=act_user.username, email=act_user.email,password=act_user.password)
    except UserNotFound:
      raise HTTPException(status_code=404, detail="USER NOT FOUND")
  
    return user

@router.delete("/{id}")
def delete_user(id:int,user:User = Depends(admin_required), db:Session= Depends(get_db)):
    repository = SQLAlchemyUserRepository(db)
    delete_case = DeleteUserCase(repository)
    try:
     user = delete_case.execute(id)
    except UserNotFound:
         raise HTTPException(status_code=404, detail="USER NOT FOUND")
    except ValueError:
         raise HTTPException(status_code=401, detail="USER IS ALREADY INACTIVE")
    return f"User {user.username} successfully deleted"

@router.patch("/make-admin/{id}")
def make_admin(id:int, user:User = Depends(admin_required), db:Session = Depends(get_db)):
    
    repository = SQLAlchemyUserRepository(db)
    make_admin_case = MakeAdminCase(repository)
    try:
     user_act = make_admin_case.execute(id)
    except UserNotFound:
          raise HTTPException(status_code=404, detail="USER NOT FOUND")
    except ValueError:
          raise HTTPException(status_code=400, detail="USER IS ALREADY AN ADMIN")
    return f"User {user_act.username}, now is admin, promoted by {user.username}"

@router.patch("/remove-admin/{id}")
def remove_admin(id:int, user:User = Depends(admin_required), db:Session = Depends(get_db)):
    
    repository = SQLAlchemyUserRepository(db)
    make_admin_case = RemoveAdminCase(repository)
    try:
     user_act = make_admin_case.execute(id)
    except UserNotFound:
          raise HTTPException(status_code=404, detail="USER NOT FOUND")
    except ValueError:  
          raise HTTPException(status_code=400, detail="USER IS NOT AN ADMIN")

    return f"User {user_act.username},is no longer admin, removed by {user.username}"
