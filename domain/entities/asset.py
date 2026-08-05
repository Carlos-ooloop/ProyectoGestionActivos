from dataclasses import dataclass
from datetime import datetime, date
from typing import Optional

@dataclass
class AssetEntity:
        name : str
        description : str
        serial_number : str
        asset_type : int
        location : int
        purchase_price : float
        model_id : int
        assigned_to : Optional[int] = None
        status : Optional[int] = None 
        asset_code : Optional[str] = None
        id : Optional[int] = None
        deleted_at : Optional[datetime] = None
        
@dataclass
class AssetEntityUpdate:        
        name : Optional[str] = None
        description : Optional[str] = None
        asset_type : Optional[int] = None
        purchase_date : Optional[datetime] = None
        status : Optional[int] = None
        assigned_to : Optional[int] = None
        location : Optional[int] = None
        purchase_price : Optional[float] = None
        model_id : Optional[int] = None
        serial_number : Optional[str] = None
    