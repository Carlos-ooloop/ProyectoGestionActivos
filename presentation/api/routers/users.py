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
from domain.entities.audit_log import AuditLogEntity
from infrastructure.repositories.audit_log_repository import SQLAlchemyAuditLogRepository
from application.use_cases.audit_log_cases import CreateAuditLogCase


router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/register")
def create_user(new_user:UserCreate,db:Session = Depends(get_db)):
    
    repository = SQLAlchemyUserRepository(db)
    use_case = CreateUserCase(repository)
    try:
      user = use_case.execute(username= new_user.username, email=new_user.email,password=new_user.password)
    except UserAlreadyExists:
        raise HTTPException(status_code=400, detail="USER ALREADY EXISTS")  
    
    audit_repo = SQLAlchemyAuditLogRepository(db)
    log_audit = CreateAuditLogCase(audit_repo)
    log_audit.execute(AuditLogEntity(
        entity_type="user",
        action="CREATE",
        entity_id=user.id,
        details=f"User {user.username} created with role {user.role}"
    ))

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
  
    audit_repo = SQLAlchemyAuditLogRepository(db)
    log_audit = CreateAuditLogCase(audit_repo)
    log_audit.execute(AuditLogEntity(
        entity_type="user",
        action="UPDATE",
        entity_id=user.id,
        user_id=auth.id,
        details=f"User {user.username} updated by {auth.username}"
    ))

    return user

@router.delete("/{id}")
def delete_user(id:int,user:User = Depends(admin_required), db:Session= Depends(get_db)):
    repository = SQLAlchemyUserRepository(db)
    delete_case = DeleteUserCase(repository)
    try:
     user_deleted = delete_case.execute(id)
    except UserNotFound:
         raise HTTPException(status_code=404, detail="USER NOT FOUND")
    except ValueError:
         raise HTTPException(status_code=401, detail="USER IS ALREADY INACTIVE")
    
    audit_repo = SQLAlchemyAuditLogRepository(db)
    log_audit = CreateAuditLogCase(audit_repo)
    log_audit.execute(AuditLogEntity(
        entity_type="user",
        action="DELETE",
        entity_id=user_deleted.id,
        user_id=user.id,
        details=f"User {user_deleted.username} deactivated by {user.username}"
    ))

    return f"User {user_deleted.username} successfully deleted"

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
    
    audit_repo = SQLAlchemyAuditLogRepository(db)
    log_audit = CreateAuditLogCase(audit_repo)
    log_audit.execute(AuditLogEntity(
        entity_type="user",
        action="ADMIN_PROMOTED",
        entity_id=user_act.id,
        user_id=user.id,
        details=f"User {user_act.username} promoted to admin by {user.username}"
    ))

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
    
    audit_repo = SQLAlchemyAuditLogRepository(db)
    log_audit = CreateAuditLogCase(audit_repo)
    log_audit.execute(AuditLogEntity(
        entity_type="user",
        action="ADMIN_REMOVED",
        entity_id=user_act.id,
        user_id=user.id,
        details=f"User {user_act.username} removed from admin by {user.username}"
    ))

    return f"User {user_act.username},is no longer admin, removed by {user.username}"
