from sqlalchemy import Column, Integer, String, Text, DateTime, Float
from sqlalchemy.sql import func

from ..database import Base


class Moment(Base):
    """甜蜜瞬间模型"""
    __tablename__ = "moments"
    
    id = Column(Integer, primary_key=True, index=True)
    image_url = Column(String(500), nullable=False)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=False)
    date = Column(String(20), index=True, nullable=False)
    aspect_ratio = Column(Float, default=0.75)  # 默认4:3比例
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
