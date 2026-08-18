from domain.entities.audit_log import AuditLogEntity

class CreateAuditLogCase:
    def __init__(self, repository):
        self.repository = repository

    def execute(self, audit_log: AuditLogEntity):
        return self.repository.create(audit_log)


class GetAllAuditLogsCase:
    def __init__(self, repository):
        self.repository = repository

    def execute(self):
        return self.repository.get_all()


class GetAuditLogsByUserCase:
    def __init__(self, repository):
        self.repository = repository

    def execute(self, user_id: int):
        return self.repository.get_by_user_id(user_id)


class GetAuditLogsByEntityTypeCase:
    def __init__(self, repository):
        self.repository = repository

    def execute(self, entity_type: str):
        return self.repository.get_by_entity_type(entity_type)
