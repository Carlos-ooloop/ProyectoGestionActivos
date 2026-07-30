from infrastructure.data.models.assets.asset import Asset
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