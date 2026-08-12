from sqlalchemy import Integer, String, ForeignKey
from sqlalchemy.orm import relationship, Mapped,mapped_column
from core.database import Base


class Inventory(Base):
    __tablename__ = "inventory"
    
    id: Mapped [int] = mapped_column(Integer,primary_key=True,index=True)
    model_id : Mapped[int] = mapped_column(Integer, ForeignKey("model.id"),nullable=False,unique=True)
    quantity : Mapped[int] = mapped_column(Integer,nullable=False,default=0)
    
    
    model_rel = relationship("Asset_Model", back_populates="inventory_rel")