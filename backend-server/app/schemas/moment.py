from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class MomentBase(BaseModel):
    """甜蜜瞬间基础模型"""
    image_url: str = Field(..., description="图片URL")
    title: str = Field(..., description="标题")
    description: str = Field(..., description="描述")
    date: str = Field(..., description="日期，格式如：2022.08.15")
    aspect_ratio: float = Field(default=0.75, description="图片宽高比")


class MomentCreate(MomentBase):
    """创建甜蜜瞬间模型"""
    pass


class MomentUpdate(BaseModel):
    """更新甜蜜瞬间模型"""
    image_url: Optional[str] = None
    title: Optional[str] = None
    description: Optional[str] = None
    date: Optional[str] = None
    aspect_ratio: Optional[float] = None


class MomentResponse(MomentBase):
    """甜蜜瞬间响应模型"""
    id: int
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True


class MomentListResponse(BaseModel):
    """甜蜜瞬间列表响应模型"""
    items: List[MomentResponse]
    total: int
