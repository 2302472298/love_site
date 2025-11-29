from typing import List, Optional
from sqlalchemy.orm import Session

from ..models import StoryTimeline
from ..schemas import StoryTimelineCreate, StoryTimelineUpdate
from ..utils.string_utils import sanitize_string
from ..errors.exceptions import NotFoundException, ValidationError


class StoryService:
    """故事时间线服务类"""
    
    @staticmethod
    def get_all_timelines(db: Session) -> List[StoryTimeline]:
        """获取所有故事时间线项目"""
        return db.query(StoryTimeline).order_by(StoryTimeline.date.desc()).all()
    
    @staticmethod
    def get_timeline_by_id(db: Session, timeline_id: int) -> StoryTimeline:
        """根据ID获取故事时间线项目"""
        timeline = db.query(StoryTimeline).filter(StoryTimeline.id == timeline_id).first()
        if not timeline:
            raise NotFoundException(f"时间线项目 {timeline_id} 未找到")
        return timeline
    
    @staticmethod
    def create_timeline(db: Session, timeline_data: StoryTimelineCreate) -> StoryTimeline:
        """创建新的故事时间线项目"""
        # 验证side字段
        if timeline_data.side not in ["left", "right"]:
            raise ValidationError("side字段只能是'left'或'right'")
        
        # 清理字符串字段
        cleaned_data = {
            "date": timeline_data.date,
            "title": sanitize_string(timeline_data.title),
            "content": sanitize_string(timeline_data.content),
            "side": timeline_data.side,
            "image_url": sanitize_string(timeline_data.image_url) if timeline_data.image_url else None
        }
        
        # 创建新的时间线项目
        db_timeline = StoryTimeline(**cleaned_data)
        db.add(db_timeline)
        db.commit()
        db.refresh(db_timeline)
        return db_timeline
    
    @staticmethod
    def update_timeline(
        db: Session, 
        timeline_id: int, 
        timeline_data: StoryTimelineUpdate
    ) -> StoryTimeline:
        """更新故事时间线项目"""
        # 获取现有时间线项目
        db_timeline = StoryService.get_timeline_by_id(db, timeline_id)
        
        # 验证side字段（如果提供）
        if timeline_data.side is not None and timeline_data.side not in ["left", "right"]:
            raise ValidationError("side字段只能是'left'或'right'")
        
        # 准备更新数据
        update_data = timeline_data.model_dump(exclude_unset=True)
        
        # 清理字符串字段
        if "title" in update_data:
            update_data["title"] = sanitize_string(update_data["title"])
        if "content" in update_data:
            update_data["content"] = sanitize_string(update_data["content"])
        if "image_url" in update_data:
            update_data["image_url"] = sanitize_string(update_data["image_url"])
        
        # 更新字段
        for field, value in update_data.items():
            setattr(db_timeline, field, value)
        
        db.commit()
        db.refresh(db_timeline)
        return db_timeline
    
    @staticmethod
    def delete_timeline(db: Session, timeline_id: int) -> bool:
        """删除故事时间线项目"""
        # 获取现有时间线项目
        db_timeline = StoryService.get_timeline_by_id(db, timeline_id)
        
        # 删除项目
        db.delete(db_timeline)
        db.commit()
        return True
    
    @staticmethod
    def get_timelines_by_date_range(
        db: Session, 
        start_date: Optional[str] = None, 
        end_date: Optional[str] = None
    ) -> List[StoryTimeline]:
        """根据日期范围获取时间线项目"""
        query = db.query(StoryTimeline)
        
        if start_date:
            query = query.filter(StoryTimeline.date >= start_date)
        if end_date:
            query = query.filter(StoryTimeline.date <= end_date)
        
        return query.order_by(StoryTimeline.date.desc()).all()
