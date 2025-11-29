from typing import Optional, Dict, List, Any
from sqlalchemy.orm import Session
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status

from ..models.likes import Like, LikeCount, ContentType
from ..models.message import Message
from ..schemas.likes import LikeRequest, LikeResponse, LikeBatchRequest


class LikesService:
    """点赞服务类"""
    
    @staticmethod
    def toggle_like(db: Session, like_request: LikeRequest, session_id: str, 
                   ip_address: Optional[str] = None, user_agent: Optional[str] = None) -> LikeResponse:
        """切换点赞状态（点赞或取消点赞）"""
        # 验证内容是否存在
        if like_request.content_type == ContentType.message:
            content = db.query(Message).filter(
                Message.id == like_request.content_id,
                Message.is_published == True
            ).first()
            if not content:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="留言不存在"
                )
        # 这里可以添加对story内容的验证
        
        # 检查是否已经点赞
        existing_like = db.query(Like).filter(
            Like.content_type == like_request.content_type,
            Like.content_id == like_request.content_id,
            Like.session_id == session_id
        ).first()
        
        # 获取或创建点赞计数
        like_count = db.query(LikeCount).filter(
            LikeCount.content_type == like_request.content_type,
            LikeCount.content_id == like_request.content_id
        ).first()
        
        if not like_count:
            like_count = LikeCount(
                content_type=like_request.content_type,
                content_id=like_request.content_id,
                count=0
            )
            db.add(like_count)
            db.commit()
            db.refresh(like_count)
        
        if existing_like:
            # 取消点赞
            db.delete(existing_like)
            like_count.count = max(0, like_count.count - 1)
            db.commit()
            
            return LikeResponse(
                is_liked=False,
                likes_count=like_count.count,
                message="取消点赞成功"
            )
        else:
            # 添加点赞
            try:
                new_like = Like(
                    content_type=like_request.content_type,
                    content_id=like_request.content_id,
                    session_id=session_id,
                    ip_address=ip_address,
                    user_agent=user_agent
                )
                db.add(new_like)
                like_count.count += 1
                db.commit()
                
                return LikeResponse(
                    is_liked=True,
                    likes_count=like_count.count,
                    message="点赞成功"
                )
            except IntegrityError:
                # 处理并发情况下的重复点赞
                db.rollback()
                existing_like = db.query(Like).filter(
                    Like.content_type == like_request.content_type,
                    Like.content_id == like_request.content_id,
                    Like.session_id == session_id
                ).first()
                if existing_like:
                    return LikeResponse(
                        is_liked=True,
                        likes_count=like_count.count,
                        message="您已经点过赞了"
                    )
                raise
    
    @staticmethod
    def get_like_status(db: Session, content_type: str, content_id: int, 
                       session_id: Optional[str] = None) -> Dict[str, Any]:
        """获取内容的点赞状态"""
        # 获取点赞计数
        like_count = db.query(LikeCount).filter(
            LikeCount.content_type == content_type,
            LikeCount.content_id == content_id
        ).first()
        
        count = like_count.count if like_count else 0
        
        # 检查用户是否点赞
        is_liked = False
        if session_id:
            like = db.query(Like).filter(
                Like.content_type == content_type,
                Like.content_id == content_id,
                Like.session_id == session_id
            ).first()
            is_liked = like is not None
        
        return {
            "is_liked": is_liked,
            "likes_count": count
        }
    
    @staticmethod
    def get_batch_like_status(db: Session, batch_request: LikeBatchRequest, 
                            session_id: Optional[str] = None) -> Dict[str, Dict[str, Any]]:
        """批量获取内容的点赞状态"""
        # 提取所有内容ID
        content_type_ids = []
        for item in batch_request.items:
            content_type_ids.append((item.content_type, item.content_id))
        
        # 查询点赞计数
        content_ids = [(ContentType(item.content_type), item.content_id) for item in batch_request.items]
        like_counts = db.query(
            LikeCount.content_type,
            LikeCount.content_id,
            LikeCount.count
        ).filter(
            (LikeCount.content_type, LikeCount.content_id).in_(content_ids)
        ).all()
        
        # 转换为字典便于查询
        counts_dict = {f"{count.content_type.value}_{count.content_id}": count.count 
                      for count in like_counts}
        
        # 查询用户点赞状态
        user_likes = {}
        if session_id:
            likes = db.query(
                Like.content_type,
                Like.content_id
            ).filter(
                (Like.content_type, Like.content_id).in_(content_ids),
                Like.session_id == session_id
            ).all()
            user_likes = {f"{like.content_type.value}_{like.content_id}": True for like in likes}
        
        # 构建响应数据
        result = {}
        for item in batch_request.items:
            key = f"{item.content_type}_{item.content_id}"
            result[key] = {
                "is_liked": user_likes.get(key, False),
                "likes_count": counts_dict.get(key, 0)
            }
        
        return result
    
    @staticmethod
    def get_share_config() -> Dict[str, Any]:
        """获取分享配置"""
        # 这里可以从配置文件或数据库中读取
        return {
            "site_title": "我们的爱情故事",
            "site_description": "记录我们从相识、相知到相爱的美好时光",
            "site_url": "https://example.com",
            "site_image": "https://example.com/assets/share.jpg",
            "wechat_appid": None,
            "supported_platforms": ["wechat", "weibo", "qq", "copy"]
        }
    
    @staticmethod
    def generate_share_link(platform: str, title: Optional[str] = None, 
                          desc: Optional[str] = None, image: Optional[str] = None) -> Dict[str, Any]:
        """生成分享链接"""
        # 基础配置
        base_config = LikesService.get_share_config()
        
        # 默认值
        share_title = title or base_config["site_title"]
        share_desc = desc or base_config["site_description"]
        share_image = image or base_config["site_image"]
        share_url = base_config["site_url"]
        
        if platform == "weibo":
            # 微博分享链接
            from urllib.parse import quote
            weibo_url = (
                f"https://service.weibo.com/share/share.php?"  
                f"url={quote(share_url)}&"  
                f"title={quote(share_title)}&"  
                f"pic={quote(share_image)}&"  
                f"appkey="
            )
            return {
                "platform": "weibo",
                "share_url": weibo_url,
                "qrcode_data": None
            }
        elif platform == "qq":
            # QQ空间分享链接
            from urllib.parse import quote
            qq_url = (
                f"https://connect.qq.com/widget/shareqq/index.html?"  
                f"url={quote(share_url)}&"  
                f"title={quote(share_title)}&"  
                f"desc={quote(share_desc)}&"  
                f"pics={quote(share_image)}&"  
                f"summary={quote(share_desc)}"
            )
            return {
                "platform": "qq",
                "share_url": qq_url,
                "qrcode_data": None
            }
        elif platform == "wechat":
            # 微信分享需要生成二维码
            # 这里简化处理，实际项目中可能需要使用微信API或第三方服务
            # 目前返回空，前端可以使用其他方式生成二维码
            return {
                "platform": "wechat",
                "share_url": None,
                "qrcode_data": None  # 实际应该是base64编码的二维码图片
            }
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="不支持的分享平台"
            )
