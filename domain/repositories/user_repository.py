from abc import ABC, abstractmethod

class UserRepository(ABC):
    @abstractmethod
    def create(self,user):
        pass
    @abstractmethod
    def get_by_email(self,email):
        pass
    @abstractmethod
    def comprobate_username(self,comp_username):
        pass
    @abstractmethod
    def get_users(self):
        pass
    @abstractmethod
    def get_by_id(self,id):
        pass
    @abstractmethod
    def act_user(self,user):
        pass