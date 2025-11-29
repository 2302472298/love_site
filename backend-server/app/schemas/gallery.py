from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class GalleryImageBase(BaseModel):
    """记忆画廊图片基础模型"""
    image_url: str = Field(..., description="图片URL")
    title: str = Field(..., description="标题")
    category: str = Field(..., description="分类，如：旅行记忆、约会时光等")


class GalleryImageCreate(GalleryImageBase):
    """创建记忆画廊图片模型"""
    pass


class GalleryImageUpdate(BaseModel):
    """更新记忆画廊图片模型"""
    image_url: Optional[str] = None
    title: Optional[str] = None
    category: Optional[str] = None


class GalleryImageResponse(GalleryImageBase):
    """记忆画廊图片响应模型"""
    id: int
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True


class GalleryImageListResponse(BaseModel):
    """记忆画廊图片列表响应模型"""
    items: List[GalleryImageResponse]
    total: int
