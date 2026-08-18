from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class AuditLogEntity:
    entity_type: str
    action: str
    entity_id: Optional[int] = None
    user_id: Optional[int] = None
    details: Optional[str] = None
    old_value: Optional[str] = None
    new_value: Optional[str] = None
    id: Optional[int] = None
    timestamp: Optional[datetime] = None
