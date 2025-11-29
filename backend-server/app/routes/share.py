from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import hashlib
import uuid

from app.database import get_db
from app.models import Message, StoryTimeline, Moment, LikeCount, ContentType
from app.schemas.share import ShareConfigResponse, ShareLinkRequest, ShareLinkResponse

router = APIRouter(prefix="/share", tags=["share"])

@router.get("/config/{content_type}/{content_id}", response_model=ShareConfigResponse)
async def get_share_config(content_type: str, content_id: int, db: Session = Depends(get_db)):
    """获取分享配置"""
    # 验证内容类型
    valid_types = [ContentType.story.value, ContentType.message.value, ContentType.moment.value]
    if content_type not in valid_types:
        raise HTTPException(status_code=400, detail=f"Invalid content_type. Must be one of {valid_types}")
    
    # 验证内容是否存在
    content = None
    if content_type == ContentType.story.value:
        content = db.query(Story).filter(Story.id == content_id).first()
    elif content_type == ContentType.message.value:
        content = db.query(Message).filter(Message.id == content_id).first()
    elif content_type == ContentType.moment.value:
        content = db.query(Moment).filter(Moment.id == content_id).first()
    
    if not content:
        raise HTTPException(status_code=404, detail=f"Content not found: {content_type} with id {content_id}")
    
    # 获取或创建分享链接
    # 注意：这里我们简单生成一个分享链接，实际应用中可能需要更复杂的逻辑
    # 例如，从数据库中查询或生成唯一的分享标识符
    
    # 生成唯一的分享ID
    share_id = hashlib.md5(f"{content_type}:{content_id}:{datetime.now()}".encode()).hexdigest()[:16]
    
    # 构建分享链接
    share_link = f"http://localhost:8000/share/{content_type}/{content_id}/{share_id}"
    
    # 获取分享计数（这里我们模拟数据，实际应该从数据库获取）
    share_count = 0
    
    return ShareConfigResponse(
        shareLink=share_link,
        shareCount=share_count
    )

@router.post("/link", response_model=ShareLinkResponse)
async def generate_share_link(request: ShareLinkRequest, db: Session = Depends(get_db)):
    """生成分享链接"""
    # 验证内容类型
    valid_types = [ContentType.story.value, ContentType.message.value, ContentType.moment.value]
    if request.contentType not in valid_types:
        raise HTTPException(status_code=400, detail=f"Invalid contentType. Must be one of {valid_types}")
    
    # 验证内容是否存在
    content = None
    if request.contentType == ContentType.story.value:
        content = db.query(Story).filter(Story.id == request.contentId).first()
    elif request.contentType == ContentType.message.value:
        content = db.query(Message).filter(Message.id == request.contentId).first()
    elif request.contentType == ContentType.moment.value:
        content = db.query(Moment).filter(Moment.id == request.contentId).first()
    
    if not content:
        raise HTTPException(status_code=404, detail=f"Content not found: {request.contentType} with id {request.contentId}")
    
    # 生成唯一的分享ID
    unique_id = str(uuid.uuid4())[:8]
    timestamp = int(datetime.now().timestamp())
    
    # 生成分享参数
    params = {
        "ct": request.contentType,
        "id": request.contentId,
        "t": timestamp,
        "uid": unique_id,
    }
    
    # 构建参数字符串
    param_str = "&".join([f"{k}={v}" for k, v in params.items()])
    
    # 生成签名（简单实现，实际应该更复杂）
    signature = hashlib.md5(f"{param_str}:secret_key".encode()).hexdigest()
    
    # 构建完整的分享链接
    base_url = request.shareUrl or "http://localhost:8000"
    share_link = f"{base_url}?{param_str}&s={signature}"
    
    # 如果有自定义标题和描述，可以添加到链接中
    if request.title:
        share_link += f"&title={request.title}"
    if request.description:
        share_link += f"&desc={request.description}"
    
    return ShareLinkResponse(
        shareLink=share_link
    )

@router.get("/{content_type}/{content_id}/{share_id}")
async def share_page(content_type: str, content_id: int, share_id: str, db: Session = Depends(get_db)):
    """分享页面 - 重定向到相应的内容页面"""
    # 这里可以记录分享访问次数
    # 然后重定向到相应的内容页面
    
    # 构建重定向URL
    if content_type == ContentType.story.value:
        redirect_url = f"http://localhost:8000/story?id={content_id}"
    elif content_type == ContentType.message.value:
        redirect_url = f"http://localhost:8000/messages?id={content_id}"
    elif content_type == ContentType.moment.value:
        redirect_url = f"http://localhost:8000/moments?id={content_id}"
    else:
        redirect_url = "http://localhost:8000"
    
    # 返回重定向
    from fastapi.responses import RedirectResponse
    return RedirectResponse(url=redirect_url, status_code=302)