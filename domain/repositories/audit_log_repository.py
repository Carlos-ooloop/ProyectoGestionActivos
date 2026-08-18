from abc import ABC, abstractmethod

class AuditLogRepository(ABC):
    @abstractmethod
    def create(self, audit_log):
        pass
    @abstractmethod
    def get_all(self):
        pass
    @abstractmethod
    def get_by_user_id(self, user_id):
        pass
    @abstractmethod
    def get_by_entity_type(self, entity_type):
        pass
