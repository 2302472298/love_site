from sqlalchemy import Column, Integer, String, DateTime, Enum, UniqueConstraint
from sqlalchemy.sql import func
import enum

from ..database import Base


class ContentType(str, enum.Enum):
    """内容类型枚举"""
    story = "story"
    message = "message"


class Like(Base):
    """点赞记录模型"""
    __tablename__ = "likes"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    content_type = Column(Enum(ContentType), nullable=False, comment="点赞内容类型")
    content_id = Column(Integer, nullable=False, comment="点赞内容ID")
    session_id = Column(String(100), nullable=False, comment="会话标识")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="点赞时间")
    ip_address = Column(String(50), nullable=True, comment="用户IP地址")
    user_agent = Column(String(255), nullable=True, comment="用户代理信息")
    
    # 确保每个会话对同一内容只能点赞一次
    __table_args__ = (
        UniqueConstraint('content_type', 'content_id', 'session_id', name='unique_like'),
    )


class LikeCount(Base):
    """点赞计数模型"""
    __tablename__ = "likes_count"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    content_type = Column(Enum(ContentType), nullable=False, comment="内容类型")
    content_id = Column(Integer, nullable=False, comment="内容ID")
    count = Column(Integer, default=0, comment="点赞数量")
    
    # 确保每个内容只有一条计数记录
    __table_args__ = (
        UniqueConstraint('content_type', 'content_id', name='unique_content'),
    )
