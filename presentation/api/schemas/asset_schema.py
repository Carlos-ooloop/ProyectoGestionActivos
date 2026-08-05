from pydantic import BaseModel
from typing import Optional, Any
from datetime import datetime


class AssetCreate(BaseModel):
        name : str
        description : str
        serial_number : str
        asset_type : int
        asset_code: Optional[str] = None
        status : Optional[int] = None
        assigned_to : int
        location : int
        purchase_price : float
        model_id : int
        id : Optional[int] = None

class AssetPatch(BaseModel):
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
        
class AssetResponseModel(BaseModel):
        id : int
        name : str
        description : str
        serial_number : str
        asset_type : int
        purchase_date : datetime
        status : int
        assigned_to : int
        location : int
        purchase_price : float
        model_id : int
        asset_code : str
        deleted_at : Optional[datetime] = None