from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.sql import func

from ..database import Base


class Countdown(Base):
    """重要日期倒计时模型"""
    __tablename__ = "countdowns"
    
    id = Column(Integer, primary_key=True, index=True)
    target_date = Column(String(50), nullable=False)  # 日期时间字符串，格式如: 2024-12-25T12:00:00
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
