from domain.entities.stock import InventoryEntity
from infrastructure.data.models.stock import Inventory

class FakeInventoryRepository:
    def __init__(self):
        self.model_ids = []
        self.quantity = 0
        self.next_id = 1
    def get_by_model_id(self,model_id:int):
        for i in self.model_ids:
            if i == model_id:
                return i 
        return None    
    def create(self, inventory:InventoryEntity):
        pass
        
    def increase(self,model_id : int,quantity:int = 1):
        
         asset = self.get_by_model_id(model_id)
         if not asset:
             self.model_ids.append(1)
             self.quantity = 1
             self.next_id +=1
                    
    def decrease(self,model_id:int,quantity:int = 1):
         asset = self.get_by_model_id(model_id)
         if not asset:
             return None
         self.quantity -= 1
         
    def get_all(self):
        pass