from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.database import get_db
from infrastructure.repositories.audit_log_repository import SQLAlchemyAuditLogRepository
from application.use_cases.audit_log_cases import GetAllAuditLogsCase, GetAuditLogsByUserCase, GetAuditLogsByEntityTypeCase
from presentation.api.schemas.audit_log import AuditLogResponseModel
from presentation.api.routers.auth import admin_required
from infrastructure.data.models.user import User

router = APIRouter(prefix="/audit-logs", tags=["Audit Logs"])


@router.get("/", response_model=list[AuditLogResponseModel])
def get_all_logs(user: User = Depends(admin_required), db: Session = Depends(get_db)):
    repository = SQLAlchemyAuditLogRepository(db)
    use_case = GetAllAuditLogsCase(repository)
    return use_case.execute()


@router.get("/user/{user_id}", response_model=list[AuditLogResponseModel])
def get_logs_by_user(user_id: int, user: User = Depends(admin_required), db: Session = Depends(get_db)):
    repository = SQLAlchemyAuditLogRepository(db)
    use_case = GetAuditLogsByUserCase(repository)
    return use_case.execute(user_id)


@router.get("/entity/{entity_type}", response_model=list[AuditLogResponseModel])
def get_logs_by_entity(entity_type: str, user: User = Depends(admin_required), db: Session = Depends(get_db)):
    repository = SQLAlchemyAuditLogRepository(db)
    use_case = GetAuditLogsByEntityTypeCase(repository)
    return use_case.execute(entity_type)
