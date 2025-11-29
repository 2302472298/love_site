from pydantic import BaseModel, Field
from typing import Literal, Dict, List, Optional
from datetime import datetime


class LikeRequest(BaseModel):
    """点赞请求模型"""
    content_type: Literal["story", "message"] = Field(..., description="内容类型")
    content_id: int = Field(..., gt=0, description="内容ID")


class LikeResponse(BaseModel):
    """点赞响应模型"""
    is_liked: bool
    likes_count: int
    message: str = ""
    
    class Config:
        from_attributes = True


class LikeStatusResponse(BaseModel):
    """点赞状态响应模型"""
    is_liked: bool
    likes_count: int
    
    class Config:
        from_attributes = True


class LikeBatchItem(BaseModel):
    """批量点赞项模型"""
    content_type: Literal["story", "message"]
    content_id: int


class LikeBatchRequest(BaseModel):
    """批量点赞请求模型"""
    items: List[LikeBatchItem]


class LikeBatchResponse(BaseModel):
    """批量点赞响应模型"""
    status: Dict[str, LikeStatusResponse]
    
    class Config:
        from_attributes = True


class ShareConfigResponse(BaseModel):
    """分享配置响应模型"""
    site_title: str
    site_description: str
    site_url: str
    site_image: str
    wechat_appid: Optional[str] = None
    supported_platforms: List[str]
    
    class Config:
        from_attributes = True


class ShareLinkResponse(BaseModel):
    """分享链接响应模型"""
    platform: str
    share_url: Optional[str] = None
    qrcode_data: Optional[str] = None
    
    class Config:
        from_attributes = True
