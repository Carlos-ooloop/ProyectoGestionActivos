from infrastructure.data.models.asset import Asset,Asset_Brand,Asset_Location,Asset_Model,Asset_Status,Asset_type
from infrastructure.data.models.user import User
from dataclasses import asdict
from domain.entities.asset import AssetEntity,AssetEntityUpdate

class SQLAlchemyAssetRepository:
    def __init__(self,db):
       self.db = db
    def create(self,asset:AssetEntity):
        
        asset_data = asdict(asset)
        
        asset_data.pop("id", None)
        
        asset_model = Asset(**asset_data)
        
        self.db.add(asset_model)
        self.db.commit()
        self.db.refresh(asset_model)
        return asset_model
    
    def asset_exists_serial_number(self,comp_serial_number):
        asset_exists = self.db.query(Asset).filter(Asset.serial_number == comp_serial_number).first() 
        return asset_exists
    
    def asset_exists_asset_code(self,comp_asset_code):
        asset_exists = self.db.query(Asset).filter(Asset.asset_code == comp_asset_code).first()
        return asset_exists
    
    def asset_get_by_id(self,id):
        asset = self.db.query(Asset).filter(Asset.id == id).first()
        return asset
    
    def act_asset(self,asset):
        self.db.commit()
        self.db.refresh(asset)
        
    def get_all(self):
        assets = self.db.query(Asset).all()    
        return assets
    
    def asset_exists_location(self, location_id:int):
        
        asset = self.db.query(Asset_Location).filter(Asset_Location.id == location_id).first()
        return asset
    def asset_exists_asset_type(self, assettype_id : int):
        
        asset = self.db.query(Asset_type).filter(Asset_type.id == assettype_id).first()
        return asset
    def asset_exists_model(self, assetmodel_id:int):
        
        asset = self.db.query(Asset_Model).filter(Asset_Model.id == assetmodel_id).first()
        return asset
    def asset_exists_status(self, asset_status_id:int):
        
        asset = self.db.query(Asset_Status).filter(Asset_Status.id == asset_status_id).first()
        return asset
    def user_get_by_id(self,user_id:int):
        user = self.db.query(User).filter(User.id == user_id).first()
        return user
        