from domain.entities.asset import AssetEntity
from dataclasses import replace
from infrastructure.data.models.asset import Asset,Asset_Brand,Asset_Location,Asset_Model,Asset_Status,Asset_type

class FakeAssetRepository:
    def __init__(self):
        self.assets = []
        self.next_id = 1
        self.locations = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]
        self.models = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30]
        self.status = [1,2,3,4,5]
        self.types =  [1,2,3,4,5,6,7,8,9,10]
        self.users_ids = [1,2,3,4,5]
        
    def create(self,new_asset:AssetEntity):
        asset = replace(new_asset, id = self.next_id)
        self.assets.append(asset)
        self.next_id += 1
        return asset
    
    def asset_exists_serial_number(self,comp_serial_number):
        for asset in self.assets:
            if asset.serial_number == comp_serial_number:
                return asset
        return None   
    def asset_exists_asset_code(self,comp_asset_code):
       for asset in self.assets:
            if asset.asset_code == comp_asset_code:
                return asset
       return None  
    
    def asset_get_by_id(self,id):
     for asset in self.assets:
            if asset.id == id:
                return asset
     return None  
    def act_asset(self,asset):
        pass
        
    def get_all(self):
        pass
    
    def asset_exists_location(self, location_id:int):
        for location in self.locations:
            if location_id == location:
                return True
        return None    
    def asset_exists_asset_type(self, assettype_id : int):
        for asset_type in self.types:
            if asset_type == assettype_id:
                 return True
        return None 
        
    def asset_exists_model(self, assetmodel_id:int):
        for model in self.models:
            if model == assetmodel_id:
                 return True
        return None 
    def asset_exists_status(self, asset_status_id:int):
        for status in self.status:
            if status == asset_status_id:
                 return True
        return None 
    def user_get_by_id(self,user_id:int):
        
        for user in self.users_ids:
            if user_id == user:
                return True
        return None    
        