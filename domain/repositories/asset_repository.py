from abc import ABC, abstractmethod

class AssetRepository(ABC):
    @abstractmethod
    def create(self,asset):
        pass
    @abstractmethod
    def get_by_id(self,id):
        pass
    @abstractmethod
    def get_all(self,id):
        pass