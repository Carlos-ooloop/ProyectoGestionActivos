from domain.entities.asset import AssetEntity, AssetEntityUpdate
from domain.exceptions.asset import AssetAlreadyExists, AssetNotFound, AssetNotAssigned,AssetInactive,AssetAlreadyAssigned,AssetAlreadyActive, AssetLocationNotFound,AssetModelNotFound,AssetStatusNotFound,AssetTypeNotFound
from dataclasses import asdict
from domain.exceptions.user import UserNotFound


class CreateAssetCase:
    def __init__(self, repository, code_generator,inventory_repository):
        self.repository = repository
        self.code_generator = code_generator
        self.inventory_repository = inventory_repository
        
    def execute(self,asset:AssetEntity):
         if self.repository.asset_exists_serial_number(asset.serial_number):
             raise AssetAlreadyExists()
         if self.repository.asset_exists_location(asset.location) == None:
             raise AssetLocationNotFound()
         if self.repository.asset_exists_asset_type(asset.asset_type) == None:
             raise AssetTypeNotFound()
         if  self.repository.asset_exists_model(asset.model_id) == None:
             raise AssetModelNotFound()
         asset.asset_code = self.code_generator.generate()
         while self.repository.asset_exists_asset_code(asset.asset_code):
             asset.asset_code = self.code_generator.generate()
         created_asset = self.repository.create(asset)     
         self.inventory_repository.increase(model_id = asset.model_id, quantity = 1)    
         
         return created_asset  
             
             
class PatchAssetCase:
    def __init__(self, repository):
        self.repository = repository             
    def execute(self,id:int, asset_act:AssetEntityUpdate):
                 asset = self.repository.asset_get_by_id(id)
                 if not asset:
                     raise AssetNotFound()
                 
                 asset_update = asdict(asset_act)
                 for key,value in asset_update.items():
                     if hasattr(asset,key):
                         if value is not None:
                             if key == "location":
                                 if self.repository.asset_exists_location(value) is None:
                                     raise AssetLocationNotFound()
                             if key == "model_id":
                                 if self.repository.asset_exists_model(value) is None:
                                     raise AssetModelNotFound()
                             if key == "asset_type":
                                 if self.repository.asset_exists_asset_type(value) is None:
                                     raise AssetTypeNotFound()
                             if key == "status":
                                 if self.repository.asset_exists_status(value) is None:
                                     raise AssetStatusNotFound()
                             if key == "serial_number":
                                 if self.repository.asset_exists_serial_number(value):
                                     raise AssetAlreadyExists()    
                                             
                             setattr(asset,key,value)
                 self.repository.act_asset(asset)
                 return asset 
                 
class DeleteAssetCase:
    def __init__(self,repository,inventory_repository):
         self.repository = repository
         self.inventory_repository = inventory_repository
    def execute(self, id:int):
        asset = self.repository.asset_get_by_id(id)
        if not asset:
            raise AssetNotFound()
        if asset.status == 2:
            raise AssetInactive()
        old_model_id = asset.model_id
        asset.status = 2
        self.repository.act_asset(asset)
        self.inventory_repository.decrease(model_id = old_model_id,quantity = 1)
        return asset  
    
    
class ActiveAssetCase: 
      def __init__(self,repository,inventory_repository):
         self.repository = repository
         self.inventory_repository = inventory_repository
      def execute(self, id:int):
        asset = self.repository.asset_get_by_id(id)
        if not asset:
            raise AssetNotFound()
        if asset.status == 1:
            raise AssetAlreadyActive()
        
        asset.status = 1
        self.repository.act_asset(asset)
        self.inventory_repository.increase(model_id = asset.model_id, quantity=1)
        return asset   
    
class GetAssetCase:
      def __init__(self,repository):
         self.repository = repository
      def execute(self,id):
        asset = self.repository.asset_get_by_id(id)
        if not asset:
            raise AssetNotFound()
        return asset 
 
class GetAllAssetsCase:
      def __init__(self,repository):
         self.repository = repository
      def execute(self):
        return self.repository.get_all()
    
    
class AssignAssetCase:
      def __init__(self,repository):
            self.repository  = repository
      def execute(self,asset_id : int, user_id:int):
          asset = self.repository.asset_get_by_id(asset_id)
          if not asset:
              raise AssetNotFound()
          user = self.repository.user_get_by_id(user_id) 
          if not user:
              raise UserNotFound()
          if asset.assigned_to is not None:
              raise AssetAlreadyAssigned()
          asset.assigned_to = user_id
          self.repository.act_asset(asset)
          
          return asset   
      
      
class MoveAssetCase:
      def __init__(self,repository):
          self.repository = repository
          
      def execute(self,location_id:int,asset_id:int):
          
          asset = self.repository.asset_get_by_id(asset_id)
          if not asset:
             raise AssetNotFound()
          if self.repository.asset_exists_location(location_id) is None:
             raise AssetLocationNotFound()    
          asset.location = location_id
          
          self.repository.act_asset(asset)
          return asset              
                 
              
class ReturnAssetCase:
    def __init__(self,repository):
        self.repository = repository
        
    def execute(self, asset_id:int):
        asset = self.repository.asset_get_by_id(asset_id)
        if not asset:
            raise AssetNotFound()
            
        if asset.assigned_to == None:
            raise AssetNotAssigned()
        
        asset.location = 14
        asset.assigned_to = None
        
        self.repository.act_asset(asset)
        return asset
                    