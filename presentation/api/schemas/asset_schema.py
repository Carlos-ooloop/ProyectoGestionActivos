from pydantic import BaseModel
from typing import Optional, Any
from datetime import datetime


class AssetCreate(BaseModel):
        name : str
        description : str
        serial_number : str
        asset_type : str
        status : str
        assigned_to : int
        location : str
        brand : str
        purchase_price : float
        model_id : int
        id : Optional[int] = None

class AssetPatch(BaseModel):
        name : Optional[str] = None
        description : Optional[str] = None
        asset_type : Optional[str] = None
        purchase_date : Optional[datetime] = None
        status : Optional[str] = None
        assigned_to : Optional[int] = None
        location : Optional[str] = None
        brand : Optional[str] = None
        purchase_price : Optional[float] = None
        model_id : Optional[str] = None
        
class AssetResponseModel:
        name : str
        description : str
        serial_number : str
        asset_type : str
        purchase_date : datetime
        status : str
        assigned_to : int
        location : str
        brand : str
        purchase_price : float
        model_id : int
        asset_code : str
        id : int
        deleted_at : datetime