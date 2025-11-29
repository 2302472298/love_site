from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class CountdownBase(BaseModel):
    """重要日期倒计时基础模型"""
    target_date: str = Field(..., description="目标日期时间，格式如：2024-12-25T12:00:00")
    title: str = Field(..., description="标题")
    description: str = Field(..., description="描述")


class CountdownCreate(CountdownBase):
    """创建重要日期倒计时模型"""
    pass


class CountdownUpdate(BaseModel):
    """更新重要日期倒计时模型"""
    target_date: Optional[str] = None
    title: Optional[str] = None
    description: Optional[str] = None


class CountdownResponse(CountdownBase):
    """重要日期倒计时响应模型"""
    id: int
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True
