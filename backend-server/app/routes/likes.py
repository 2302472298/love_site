from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from typing import Optional

from ..database import get_db
from ..schemas.likes import (
    LikeRequest, LikeResponse, LikeBatchRequest, LikeBatchResponse,
    ShareConfigResponse, ShareLinkResponse
)
from ..services.likes_service import LikesService

# 创建路由器
router = APIRouter(
    prefix="/api",
    tags=["likes", "share"],
    responses={404: {"description": "Not found"}},
)


@router.post("/likes", response_model=LikeResponse)
async def toggle_like(
    request: Request,
    like_request: LikeRequest,
    db: Session = Depends(get_db)
):
    """切换点赞状态（点赞或取消点赞）"""
    # 从请求中获取session_id
    session_id = request.cookies.get("session_id")
    
    # 如果没有session_id，生成一个简单的标识
    if not session_id:
        # 这里简化处理，实际项目中可能需要更复杂的会话管理
        session_id = f"temp_{request.client.host}"
    
    # 获取客户端IP地址和User-Agent
    ip_address = request.client.host
    user_agent = request.headers.get("User-Agent")
    
    try:
        result = LikesService.toggle_like(
            db,
            like_request=like_request,
            session_id=session_id,
            ip_address=ip_address,
            user_agent=user_agent
        )
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get("/likes/status")
async def get_like_status(
    request: Request,
    content_type: str,
    content_id: int,
    db: Session = Depends(get_db)
):
    """获取内容的点赞状态"""
    # 验证内容类型
    if content_type not in ["story", "message"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="无效的内容类型"
        )
    
    # 从请求中获取session_id
    session_id = request.cookies.get("session_id")
    
    try:
        result = LikesService.get_like_status(
            db,
            content_type=content_type,
            content_id=content_id,
            session_id=session_id
        )
        return {
            "code": 200,
            "data": result,
            "message": "success"
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.post("/likes/batch", response_model=LikeBatchResponse)
async def get_batch_like_status(
    request: Request,
    batch_request: LikeBatchRequest,
    db: Session = Depends(get_db)
):
    """批量获取内容的点赞状态"""
    # 从请求中获取session_id
    session_id = request.cookies.get("session_id")
    
    try:
        status_dict = LikesService.get_batch_like_status(
            db,
            batch_request=batch_request,
            session_id=session_id
        )
        return LikeBatchResponse(status=status_dict)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get("/share/config", response_model=ShareConfigResponse)
async def get_share_config():
    """获取分享配置"""
    try:
        config = LikesService.get_share_config()
        return ShareConfigResponse(**config)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get("/share/link", response_model=ShareLinkResponse)
async def generate_share_link(
    platform: str,
    title: Optional[str] = None,
    desc: Optional[str] = None,
    image: Optional[str] = None
):
    """生成分享链接"""
    try:
        result = LikesService.generate_share_link(
            platform=platform,
            title=title,
            desc=desc,
            image=image
        )
        return ShareLinkResponse(**result)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
