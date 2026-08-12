from dataclasses import dataclass
from typing import Optional

@dataclass
class InventoryEntity:
    model_id : int
    quantity: int = 0
    id:Optional[int] = None
    

