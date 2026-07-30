from sqlalchemy import Integer, String, Boolean, DateTime,Float,ForeignKey
from sqlalchemy.orm import relationship, Mapped, mapped_column
from core.database import Base
from datetime import datetime, timezone


class Asset_Model(Base):
    __tablename__ = "model"
    
    id : Mapped[int] = mapped_column(Integer, primary_key=True, index = True)
    brand_id : Mapped[int] = mapped_column(Integer, ForeignKey("brand.id"), nullable= False)
    name: Mapped[str] = mapped_column(String(50), nullable = False)
    
    asset = relationship("Asset", back_populates = "model_id")
    brand = relationship("Asset_Brand", back_populates ="model")