from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List
from datetime import datetime


class MessageBase(BaseModel):
    """留言基础模型"""
    nickname: str = Field(..., min_length=2, max_length=50, description="留言者昵称")
    email: EmailStr = Field(..., description="留言者邮箱")
    content: str = Field(..., min_length=5, max_length=500, description="留言内容")


class MessageCreate(MessageBase):
    """创建留言模型"""
    pass


class MessageUpdate(BaseModel):
    """更新留言模型"""
    nickname: Optional[str] = Field(None, min_length=2, max_length=50)
    email: Optional[EmailStr] = None
    content: Optional[str] = Field(None, min_length=5, max_length=500)
    is_published: Optional[bool] = None


class MessageResponse(MessageBase):
    """留言响应模型"""
    id: int
    created_at: datetime
    updated_at: Optional[datetime]
    likes_count: int = 0
    is_liked: bool = False
    
    class Config:
        from_attributes = True


class MessageListResponse(BaseModel):
    """留言列表响应模型"""
    messages: List[MessageResponse]
    total: int
    page: int
    pages: int
    
    class Config:
        from_attributes = True
