from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class AuditLogResponseModel(BaseModel):
    id: int
    entity_type: str
    entity_id: Optional[int] = None
    action: str
    user_id: Optional[int] = None
    details: Optional[str] = None
    old_value: Optional[str] = None
    new_value: Optional[str] = None
    timestamp: datetime

    class Config:
        from_attributes = True
