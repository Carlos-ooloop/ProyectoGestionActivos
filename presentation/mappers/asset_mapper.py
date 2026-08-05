from domain.entities.asset import AssetEntity, AssetEntityUpdate
from presentation.api.schemas.asset_schema import AssetCreate,AssetPatch

def asset_create_to_entity(data:AssetCreate)->AssetEntity:
    
    return AssetEntity(name=data.name,
                       description=data.description,
                       serial_number=data.serial_number,
                       asset_type=data.asset_type,
                       location=data.location,
                       purchase_price=data.purchase_price,
                       model_id=data.model_id,
                       assigned_to=data.assigned_to,
                       status=1)
    
    
def asset_update_to_entity(data:AssetPatch)->AssetEntityUpdate:
    
    return AssetEntityUpdate(name=data.name,
                       description=data.description,
                       serial_number=data.serial_number,
                       asset_type=data.asset_type,
                       location=data.location,
                       purchase_price=data.purchase_price,
                       model_id=data.model_id,
                       assigned_to=data.assigned_to,
                       status=data.status)    