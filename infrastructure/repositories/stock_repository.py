from infrastructure.data.models.stock import Inventory
from domain.entities.stock import InventoryEntity


class SQLAlchemyInventoryRepository:
    def __init__(self,db):
        self.db = db
    def get_by_model_id(self,model_id:int):
        return (self.db.query(Inventory).filter(Inventory.model_id == model_id).first())
    def create(self, inventory:InventoryEntity):
        inventory_model = Inventory(model_id = inventory.model_id,quantity = inventory.quantity)
        self.db.add(inventory_model)
        self.db.commit()
        self.db.refresh(inventory_model)
        
    def increase(self,model_id : int,quantity:int = 1):
        
        inventory = self.get_by_model_id(model_id=model_id)
        if inventory == None:
            inventory = Inventory(model_id= model_id, quantity = quantity)
            self.db.add(inventory)
        else:
            inventory.quantity += quantity
        self.db.commit()
        self.db.refresh(inventory)    
                    
    def decrease(self,model_id:int,quantity:int = 1):
        inventory = self.get_by_model_id(model_id) 
        if inventory is None:
            return None
        if inventory.quantity < quantity:
            raise ValueError()
        inventory.quantity -= quantity
        
        self.db.commit()
        self.db.refresh(inventory)
    
    def get_all(self):
        return self.db.query(Inventory).all()    
               