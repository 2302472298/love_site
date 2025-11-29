from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean
from sqlalchemy.sql import func

from ..database import Base


class Message(Base):
    """留言板模型"""
    __tablename__ = "messages"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nickname = Column(String(50), nullable=False, comment="留言者昵称")
    email = Column(String(100), nullable=False, comment="留言者邮箱")
    content = Column(Text, nullable=False, comment="留言内容")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), comment="更新时间")
    ip_address = Column(String(50), nullable=True, comment="用户IP地址")
    user_agent = Column(String(255), nullable=True, comment="用户代理信息")
    is_published = Column(Boolean, default=True, comment="是否发布显示")
