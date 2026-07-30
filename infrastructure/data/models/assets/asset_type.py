from sqlalchemy import Integer, String, Boolean, DateTime,Float,ForeignKey
from sqlalchemy.orm import relationship, Mapped, mapped_column
from core.database import Base
from datetime import datetime, timezone


class Asset_type(Base):
    __tablename__ = "asset_type"
    id: Mapped[int] = mapped_column(Integer,primary_key=True ,index=True)
    name : Mapped[str] = mapped_column(String(50), nullable=False)
    description: Mapped[str] = mapped_column(String(100), nullable=False)
    
    asset = relationship("Asset", back_populates="asset_type")