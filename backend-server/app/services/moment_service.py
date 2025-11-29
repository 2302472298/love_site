from typing import List, Optional
from sqlalchemy.orm import Session

from ..models import Moment
from ..schemas import MomentCreate, MomentUpdate
from ..utils.string_utils import sanitize_string, validate_url
from ..errors.exceptions import NotFoundException, ValidationError


class MomentService:
    """甜蜜瞬间服务类"""
    
    @staticmethod
    def get_all_moments(db: Session) -> List[Moment]:
        """获取所有甜蜜瞬间"""
        return db.query(Moment).order_by(Moment.id.desc()).all()
    
    @staticmethod
    def get_moment_by_id(db: Session, moment_id: int) -> Moment:
        """根据ID获取甜蜜瞬间"""
        moment = db.query(Moment).filter(Moment.id == moment_id).first()
        if not moment:
            raise NotFoundException(f"甜蜜瞬间 {moment_id} 未找到")
        return moment
    
    @staticmethod
    def create_moment(db: Session, moment_data: MomentCreate) -> Moment:
        """创建新的甜蜜瞬间"""
        # 验证图片URL
        if moment_data.image_url and not validate_url(moment_data.image_url):
            raise ValidationError("无效的图片URL格式")
        
        # 验证宽高比
        if moment_data.aspect_ratio:
            try:
                aspect_ratio = float(moment_data.aspect_ratio)
                if aspect_ratio <= 0:
                    raise ValidationError("宽高比必须为正数")
            except ValueError:
                raise ValidationError("宽高比必须是有效的数字")
        
        # 清理字符串字段
        cleaned_data = {
            "image_url": sanitize_string(moment_data.image_url),
            "title": sanitize_string(moment_data.title),
            "description": sanitize_string(moment_data.description),
            "date": moment_data.date,
            "aspect_ratio": moment_data.aspect_ratio
        }
        
        # 创建新的甜蜜瞬间
        db_moment = Moment(**cleaned_data)
        db.add(db_moment)
        db.commit()
        db.refresh(db_moment)
        return db_moment
    
    @staticmethod
    def update_moment(
        db: Session, 
        moment_id: int, 
        moment_data: MomentUpdate
    ) -> Moment:
        """更新甜蜜瞬间"""
        # 获取现有甜蜜瞬间
        db_moment = MomentService.get_moment_by_id(db, moment_id)
        
        # 准备更新数据
        update_data = moment_data.model_dump(exclude_unset=True)
        
        # 验证图片URL（如果提供）
        if "image_url" in update_data and update_data["image_url"] and not validate_url(update_data["image_url"]):
            raise ValidationError("无效的图片URL格式")
        
        # 验证宽高比（如果提供）
        if "aspect_ratio" in update_data and update_data["aspect_ratio"]:
            try:
                aspect_ratio = float(update_data["aspect_ratio"])
                if aspect_ratio <= 0:
                    raise ValidationError("宽高比必须为正数")
            except ValueError:
                raise ValidationError("宽高比必须是有效的数字")
        
        # 清理字符串字段
        if "image_url" in update_data:
            update_data["image_url"] = sanitize_string(update_data["image_url"])
        if "title" in update_data:
            update_data["title"] = sanitize_string(update_data["title"])
        if "description" in update_data:
            update_data["description"] = sanitize_string(update_data["description"])
        
        # 更新字段
        for field, value in update_data.items():
            setattr(db_moment, field, value)
        
        db.commit()
        db.refresh(db_moment)
        return db_moment
    
    @staticmethod
    def delete_moment(db: Session, moment_id: int) -> bool:
        """删除甜蜜瞬间"""
        # 获取现有甜蜜瞬间
        db_moment = MomentService.get_moment_by_id(db, moment_id)
        
        # 删除项目
        db.delete(db_moment)
        db.commit()
        return True
    
    @staticmethod
    def get_moments_by_date_range(
        db: Session, 
        start_date: Optional[str] = None, 
        end_date: Optional[str] = None
    ) -> List[Moment]:
        """根据日期范围获取甜蜜瞬间"""
        query = db.query(Moment)
        
        if start_date:
            query = query.filter(Moment.date >= start_date)
        if end_date:
            query = query.filter(Moment.date <= end_date)
        
        return query.order_by(Moment.date.desc()).all()
