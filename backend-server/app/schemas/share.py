from pydantic import BaseModel, Field
from typing import Optional

class ShareConfigResponse(BaseModel):
    """分享配置响应模型"""
    shareLink: str = Field(..., description="分享链接")
    shareCount: int = Field(default=0, description="分享次数")
    
    class Config:
        from_attributes = True

class ShareLinkRequest(BaseModel):
    """生成分享链接请求模型"""
    contentType: str = Field(..., description="内容类型: story, message, moment")
    contentId: int = Field(..., description="内容ID")
    title: Optional[str] = Field(None, description="分享标题")
    description: Optional[str] = Field(None, description="分享描述")
    shareUrl: Optional[str] = Field(None, description="分享基础URL")
    
class ShareLinkResponse(BaseModel):
    """生成分享链接响应模型"""
    shareLink: str = Field(..., description="生成的分享链接")