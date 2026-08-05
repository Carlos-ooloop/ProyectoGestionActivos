from domain.entities.asset import AssetEntity, AssetEntityUpdate
from domain.exceptions.asset import AssetAlreadyExists, AssetNotFound, AssetNotAssigned,AssetInactive,AssetAlreadyAssigned,AssetAlreadyActive, AssetLocationNotFound,AssetModelNotFound,AssetStatusNotFound,AssetTypeNotFound
from dataclasses import asdict


class CreateAssetCase:
    def __init__(self, repository, code_generator):
        self.repository = repository
        self.code_generator = code_generator
        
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
         
         return self.repository.create(asset)    
             
             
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
    def __init__(self,repository):
         self.repository = repository
    def execute(self, id:int):
        asset = self.repository.asset_get_by_id(id)
        if not asset:
            raise AssetNotFound()
        if asset.status == 2:
            raise AssetInactive()
        asset.status = 2
        self.repository.act_asset(asset)
        return asset  
    
    
class ActiveAssetCase: 
      def __init__(self,repository):
         self.repository = repository
      def execute(self, id:int):
        asset = self.repository.asset_get_by_id(id)
        if not asset:
            raise AssetNotFound()
        if asset.status == 1:
            raise AssetAlreadyActive()
        asset.status = 1
        self.repository.act_asset(asset)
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