from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from typing import Optional

from ..database import get_db
from ..schemas.message import MessageCreate, MessageUpdate, MessageResponse, MessageListResponse
from ..services.message_service import MessageService

# 创建路由器
router = APIRouter(
    prefix="/api/messages",
    tags=["messages"],
    responses={404: {"description": "Not found"}},
)


@router.get("", response_model=MessageListResponse)
async def get_messages(
    request: Request,
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """获取留言列表，支持分页"""
    # 从请求中获取session_id（可以从cookie或请求头中获取）
    session_id = request.cookies.get("session_id")
    
    try:
        result = MessageService.get_messages(db, page=page, limit=limit, session_id=session_id)
        return MessageListResponse(**result)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.post("", response_model=MessageResponse, status_code=status.HTTP_201_CREATED)
async def create_message(
    request: Request,
    message: MessageCreate,
    db: Session = Depends(get_db)
):
    """创建新留言"""
    # 获取客户端IP地址和User-Agent
    ip_address = request.client.host
    user_agent = request.headers.get("User-Agent")
    
    try:
        db_message = MessageService.create_message(
            db, 
            message_data=message,
            ip_address=ip_address,
            user_agent=user_agent
        )
        
        # 构建响应数据
        response_data = {
            "id": db_message.id,
            "nickname": db_message.nickname,
            "email": db_message.email,
            "content": db_message.content,
            "created_at": db_message.created_at,
            "updated_at": db_message.updated_at,
            "likes_count": 0,
            "is_liked": False
        }
        
        return MessageResponse(**response_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get("/{message_id}", response_model=MessageResponse)
async def get_message(
    request: Request,
    message_id: int,
    db: Session = Depends(get_db)
):
    """获取单条留言详情"""
    # 从请求中获取session_id
    session_id = request.cookies.get("session_id")
    
    try:
        # 获取留言
        db_message = MessageService.get_message(db, message_id)
        if not db_message:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="留言不存在"
            )
        
        # 获取点赞状态
        from ..services.likes_service import LikesService
        like_status = LikesService.get_like_status(
            db, 
            content_type="message", 
            content_id=message_id,
            session_id=session_id
        )
        
        # 构建响应数据
        response_data = {
            "id": db_message.id,
            "nickname": db_message.nickname,
            "email": db_message.email,
            "content": db_message.content,
            "created_at": db_message.created_at,
            "updated_at": db_message.updated_at,
            "likes_count": like_status["likes_count"],
            "is_liked": like_status["is_liked"]
        }
        
        return MessageResponse(**response_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.put("/{message_id}", response_model=MessageResponse)
async def update_message(
    message_id: int,
    message_update: MessageUpdate,
    db: Session = Depends(get_db)
):
    """更新留言"""
    try:
        db_message = MessageService.update_message(db, message_id, message_update)
        if not db_message:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="留言不存在"
            )
        
        # 构建响应数据
        response_data = {
            "id": db_message.id,
            "nickname": db_message.nickname,
            "email": db_message.email,
            "content": db_message.content,
            "created_at": db_message.created_at,
            "updated_at": db_message.updated_at,
            "likes_count": 0,  # 简化处理，实际应该查询点赞数
            "is_liked": False
        }
        
        return MessageResponse(**response_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.delete("/{message_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_message(
    message_id: int,
    db: Session = Depends(get_db)
):
    """删除留言"""
    try:
        success = MessageService.delete_message(db, message_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="留言不存在"
            )
        return None
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
