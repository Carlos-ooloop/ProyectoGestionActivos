from sqlalchemy import Column, String, Integer, Boolean, Enum as SqlEnum,DateTime
from sqlalchemy.orm import Mapped, mapped_column,relationship
from core.database import Base
from datetime import datetime,timezone


class User(Base):
    __tablename__ = "users"
    id : Mapped[int] = mapped_column(Integer,primary_key=True,index=True)
    username : Mapped[str] = mapped_column(String(100),nullable=False,unique=True)
    email : Mapped[str] = mapped_column(String(100), nullable=False)
    password: Mapped[str] = mapped_column(String(150), nullable=False)
    role : Mapped[str] = mapped_column(String(50), default="Employee")
    is_active : Mapped[bool] = mapped_column(Boolean, default=True)
    created_at = mapped_column(DateTime, default= lambda:datetime.now(timezone.utc))
    deleted_at = mapped_column(DateTime,nullable=True)