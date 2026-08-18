from infrastructure.data.models.audit_log import AuditLog
from domain.repositories.audit_log_repository import AuditLogRepository

class SQLAlchemyAuditLogRepository(AuditLogRepository):
    def __init__(self, db):
        self.db = db

    def create(self, audit_log):
        log_model = AuditLog(
            entity_type=audit_log.entity_type,
            entity_id=audit_log.entity_id,
            action=audit_log.action,
            user_id=audit_log.user_id,
            details=audit_log.details,
            old_value=audit_log.old_value,
            new_value=audit_log.new_value,
        )
        self.db.add(log_model)
        self.db.commit()
        self.db.refresh(log_model)
        return log_model

    def get_all(self):
        return self.db.query(AuditLog).all()

    def get_by_user_id(self, user_id):
        return self.db.query(AuditLog).filter(AuditLog.user_id == user_id).all()

    def get_by_entity_type(self, entity_type):
        return self.db.query(AuditLog).filter(AuditLog.entity_type == entity_type).all()
