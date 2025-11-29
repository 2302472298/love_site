from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import func
from fastapi import HTTPException, status

from ..models.message import Message
from ..models.likes import Like, LikeCount, ContentType
from ..schemas.message import MessageCreate, MessageUpdate, MessageResponse


class MessageService:
    """留言板服务类"""
    
    @staticmethod
    def create_message(db: Session, message_data: MessageCreate, ip_address: Optional[str] = None, 
                      user_agent: Optional[str] = None) -> Message:
        """创建新留言"""
        # 检查是否过于频繁（简单的防刷机制）
        recent_messages = db.query(Message).filter(
            Message.ip_address == ip_address,
            Message.created_at > func.now() - func.interval("1 minute")
        ).count()
        
        if recent_messages >= 3:  # 每分钟最多3条留言
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="留言过于频繁，请稍后再试"
            )
        
        # 创建留言
        db_message = Message(
            nickname=message_data.nickname,
            email=message_data.email,
            content=message_data.content,
            ip_address=ip_address,
            user_agent=user_agent
        )
        
        db.add(db_message)
        db.commit()
        db.refresh(db_message)
        
        # 初始化点赞计数
        like_count = LikeCount(
            content_type=ContentType.message,
            content_id=db_message.id,
            count=0
        )
        db.add(like_count)
        db.commit()
        
        return db_message
    
    @staticmethod
    def get_message(db: Session, message_id: int) -> Optional[Message]:
        """获取单条留言"""
        return db.query(Message).filter(
            Message.id == message_id,
            Message.is_published == True
        ).first()
    
    @staticmethod
    def get_messages(db: Session, page: int = 1, limit: int = 10, 
                    session_id: Optional[str] = None) -> Dict[str, Any]:
        """获取留言列表，支持分页"""
        # 验证参数
        if page < 1:
            page = 1
        if limit < 1 or limit > 50:
            limit = 10
        
        # 计算偏移量
        offset = (page - 1) * limit
        
        # 查询总记录数
        total = db.query(func.count(Message.id)).filter(
            Message.is_published == True
        ).scalar()
        
        # 查询留言列表
        messages = db.query(Message).filter(
            Message.is_published == True
        ).order_by(
            Message.created_at.desc()
        ).offset(offset).limit(limit).all()
        
        # 查询点赞数量和用户点赞状态
        message_ids = [msg.id for msg in messages]
        likes_count = db.query(
            LikeCount.content_id,
            LikeCount.count
        ).filter(
            LikeCount.content_type == ContentType.message,
            LikeCount.content_id.in_(message_ids)
        ).all()
        
        # 转换为字典便于查询
        likes_count_dict = {count.content_id: count.count for count in likes_count}
        
        # 查询用户点赞状态
        user_likes = {}
        if session_id:
            likes = db.query(Like.content_id).filter(
                Like.content_type == ContentType.message,
                Like.content_id.in_(message_ids),
                Like.session_id == session_id
            ).all()
            user_likes = {like.content_id: True for like in likes}
        
        # 构建响应数据
        message_responses = []
        for message in messages:
            message_dict = {
                "id": message.id,
                "nickname": message.nickname,
                "email": message.email,
                "content": message.content,
                "created_at": message.created_at,
                "updated_at": message.updated_at,
                "likes_count": likes_count_dict.get(message.id, 0),
                "is_liked": user_likes.get(message.id, False)
            }
            message_responses.append(message_dict)
        
        # 计算总页数
        pages = (total + limit - 1) // limit
        
        return {
            "messages": message_responses,
            "total": total,
            "page": page,
            "pages": pages
        }
    
    @staticmethod
    def update_message(db: Session, message_id: int, message_update: MessageUpdate) -> Optional[Message]:
        """更新留言"""
        db_message = db.query(Message).filter(Message.id == message_id).first()
        if not db_message:
            return None
        
        # 更新字段
        update_data = message_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_message, field, value)
        
        db.commit()
        db.refresh(db_message)
        return db_message
    
    @staticmethod
    def delete_message(db: Session, message_id: int) -> bool:
        """删除留言（软删除）"""
        db_message = db.query(Message).filter(Message.id == message_id).first()
        if not db_message:
            return False
        
        # 软删除，设置为不发布
        db_message.is_published = False
        db.commit()
        return True
