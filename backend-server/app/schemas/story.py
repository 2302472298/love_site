from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class StoryTimelineBase(BaseModel):
    """故事时间线基础模型"""
    date: str = Field(..., description="日期，格式如：2021.02.14")
    title: str = Field(..., description="标题")
    description: str = Field(..., description="描述")
    icon: str = Field(..., description="图标类名，如：fas fa-heart")
    side: str = Field(..., description="位置，只能是left或right")


class StoryTimelineCreate(StoryTimelineBase):
    """创建故事时间线模型"""
    pass


class StoryTimelineUpdate(BaseModel):
    """更新故事时间线模型"""
    date: Optional[str] = None
    title: Optional[str] = None
    description: Optional[str] = None
    icon: Optional[str] = None
    side: Optional[str] = None


class StoryTimelineResponse(StoryTimelineBase):
    """故事时间线响应模型"""
    id: int
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True


class StoryTimelineListResponse(BaseModel):
    """故事时间线列表响应模型"""
    items: List[StoryTimelineResponse]
    total: int
