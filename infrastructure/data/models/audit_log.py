from datetime import datetime, timezone
from enum import Enum
from sqlalchemy import DateTime, Integer, String, Text, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column
from core.database import Base


class AuditEntityType(str, Enum):
    ASSET = "asset"
    INVENTORY = "inventory"
    USER = "user"
    
class AuditAction(str, Enum):
    CREATE = "CREATE"
    UPDATE = "UPDATE"
    ASSIGN = "ASSIGN"
    RETURN = "RETURN"
    ACTIVATE = "ACTIVATE"
    DEACTIVATE = "DEACTIVATE"
    DELETE = "DELETE" 
    LOGIN_SUCCESS = "LOGIN_SUCCESS"
    LOGIN_FAILED = "LOGIN_FAILED"
    ROLE_CHANGED = "ROLE_CHANGED"
    ADMIN_PROMOTED = "ADMIN_PROMOTED"
    ADMIN_REMOVED = "ADMIN_REMOVED"
    
class AuditLog(Base):
    __tablename__ = "audit_log"
    
    id : Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    entity_type : Mapped[AuditEntityType] = mapped_column(SQLEnum(AuditEntityType), nullable=False)
    entity_id : Mapped[int] = mapped_column(Integer, nullable=True)
    action : Mapped[AuditAction] = mapped_column(SQLEnum(AuditAction), nullable=False)
    user_id : Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=True)
    details : Mapped[str] = mapped_column(Text, nullable=True)
    old_value : Mapped[str] = mapped_column(Text, nullable=True)
    new_value : Mapped[str] = mapped_column(Text, nullable=True)
    timestamp = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))