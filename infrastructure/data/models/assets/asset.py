from sqlalchemy import Integer, String, Boolean, DateTime,Float,ForeignKey
from sqlalchemy.orm import relationship, Mapped, mapped_column
from core.database import Base
from datetime import datetime, timezone


class Asset(Base):
    __tablename__ = "assets"
    
    id : Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name : Mapped[str] = mapped_column(String(50),nullable=False)
    description: Mapped[str] = mapped_column(String(100), nullable=False)
    asset_code : Mapped[str] = mapped_column(String(50), nullable=False,unique=True)
    serial_number : Mapped[str] = mapped_column(String(100), nullable=False)
    asset_type : Mapped[str] = mapped_column(String(30),ForeignKey("asset_type.name"), nullable=False)
    purchase_date = mapped_column(DateTime,default= lambda:datetime.now(timezone.utc))
    purchase_price = mapped_column(Float, nullable=False)
    status : Mapped[str] = mapped_column(String(20),ForeignKey("status.name"), nullable=False,default="active")
    assigned_to : Mapped[int] = mapped_column(Integer,nullable=True)
    location : Mapped[str] = mapped_column(String(50),ForeignKey("location.name"),nullable=False)
    brand : Mapped[str] = mapped_column(String(50), nullable=False)
    model_id : Mapped[int] = mapped_column(Integer,ForeignKey("model.id"),nullable=False)
    deleted_at = mapped_column(DateTime, nullable=True)
    
    asset_type = relationship("Asset_type",back_populates= "asset")
    location = relationship("Asset_Location", back_populates="asset")
    status = relationship("Asset_Status", back_populates="asset")
    brand = relationship("Asset_Brand", back_populates="asset")
    model_id = relationship("Asset_Model", back_populates="asset")
    
    