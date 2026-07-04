from abc import ABC, abstractmethod

class UserRepository(ABC):
    @abstractmethod
    def create(self,user):
        pass
    @abstractmethod
    def get_by_email(self,email):
        pass