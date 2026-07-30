from domain.entities.asset import AssetEntity, AssetEntityUpdate
from domain.exceptions.asset import AssetAlreadyExists, AssetNotFound, AssetNotAssigned,AssetInactive,AssetAlreadyAssigned,AssetAlreadyActive
from dataclasses import asdict


class CreateAssetCase:
    def __init__(self, repository, code_generator):
        self.repository = repository
        self.code_generator = code_generator
        
    def execute(self,asset):
         if self.repository.asset_exists_serial_number(asset.serial_number):
             raise AssetAlreadyExists()
         asset.asset_code = self.code_generator.generate()
         while self.repository.asset_exists_asset_code(asset.asset_code):
             asset.asset_code = self.code_generator.generate()
         
         return self.repository.create(asset)    
             
             
class PatchAssetCase:
    def __init__(self, repository):
        self.repository = repository             
    def execute(self,id:int, asset):
                 asset = self.repository.asset_get_by_id(id)
                 if not asset:
                     raise AssetNotFound()
                 asset_update = asdict(asset)
                 for key,value in asset_update.items():
                     if hasattr(asset,key):
                         if value is not None:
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
        if asset.status == "inactive":
            raise AssetInactive()
        asset.status = "inactive"
        self.repository.act_asset(asset)
        return asset  
    
    
class ActiveAssetCase: 
      def __init__(self,repository):
         self.repository = repository
      def execute(self, id:int):
        asset = self.repository.asset_get_by_id(id)
        if not asset:
            raise AssetNotFound()
        if asset.status == "active":
            raise AssetAlreadyActive()
        asset.status = "active"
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