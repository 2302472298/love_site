from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func

from ..database import Base


class StoryTimeline(Base):
    """故事时间线模型"""
    __tablename__ = "story_timelines"
    
    id = Column(Integer, primary_key=True, index=True)
    date = Column(String(20), index=True, nullable=False)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=False)
    icon = Column(String(100), nullable=False)
    side = Column(String(10), nullable=False)  # left or right
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
