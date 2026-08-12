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
    asset_type : Mapped[int] = mapped_column(ForeignKey("asset_type.id"), nullable=False)
    purchase_date = mapped_column(DateTime,default= lambda:datetime.now(timezone.utc))
    purchase_price = mapped_column(Float, nullable=False)
    status : Mapped[int] = mapped_column(ForeignKey("status.id"), nullable=False,default=1)
    assigned_to : Mapped[int] = mapped_column(Integer,ForeignKey("users.id"),nullable=True)
    location : Mapped[int] = mapped_column(ForeignKey("location.id"),nullable=False, default=14)
    model_id : Mapped[int] = mapped_column(Integer,ForeignKey("model.id"),nullable=False)
    deleted_at = mapped_column(DateTime, nullable=True)
    
    asset_type_rel = relationship("Asset_type",back_populates= "asset_rel")
    location_rel = relationship("Asset_Location", back_populates="asset_rel")
    status_rel = relationship("Asset_Status", back_populates="asset_rel")
    model_id_rel = relationship("Asset_Model", back_populates="asset_rel")
    
class Asset_type(Base):
    __tablename__ = "asset_type"
    id: Mapped[int] = mapped_column(Integer,primary_key=True ,index=True)
    name : Mapped[str] = mapped_column(String(50),nullable=False)
    
    asset_rel = relationship("Asset", back_populates="asset_type_rel")    
    
    
class Asset_Status(Base):
    
    __tablename__ = "status"
    id: Mapped[int] = mapped_column(Integer,primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(50),nullable=False)
    
    asset_rel = relationship("Asset", back_populates="status_rel")  
    
    


class Asset_Model(Base):
    __tablename__ = "model"
    
    id : Mapped[int] = mapped_column(Integer, primary_key=True, index = True)
    brand_id : Mapped[int] = mapped_column(Integer, ForeignKey("brand.id"), nullable= False)
    name: Mapped[str] = mapped_column(String(50), nullable = False)
    
    asset_rel = relationship("Asset", back_populates = "model_id_rel")
    brand_rel = relationship("Asset_Brand", back_populates ="model_rel")      
    inventory_rel = relationship("Inventory", back_populates="model_rel")
    
class Asset_Location(Base):
    
    __tablename__ = "location"
    
    id : Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    
    asset_rel = relationship("Asset", back_populates="location_rel")   
    
    
class Asset_Brand(Base):
    
    __tablename__ = "brand"
    
    id : Mapped[int] = mapped_column(Integer, primary_key = True, index = True)
    name : Mapped[str] = mapped_column(String(20), nullable = False)
    
    model_rel = relationship("Asset_Model", back_populates = "brand_rel")    
  
    