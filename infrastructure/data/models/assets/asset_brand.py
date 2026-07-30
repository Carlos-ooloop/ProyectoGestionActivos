from sqlalchemy import Integer, String, Boolean, DateTime,Float,ForeignKey
from sqlalchemy.orm import relationship, Mapped, mapped_column
from core.database import Base
from datetime import datetime, timezone

class Asset_Brand(Base):
    
    __tablename__ = "brand"
    
    id : Mapped[int] = mapped_column(Integer, primary_key = True, index = True)
    name : Mapped[str] = mapped_column(String(20), nullable = False)
    
    model = relationship("Asset_Model", back_populates = "brand")