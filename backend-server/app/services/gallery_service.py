from typing import List, Optional
from sqlalchemy.orm import Session

from ..models import GalleryImage
from ..schemas import GalleryImageCreate, GalleryImageUpdate
from ..utils.string_utils import sanitize_string, validate_url
from ..errors.exceptions import NotFoundException, ValidationError


class GalleryService:
    """记忆画廊服务类"""
    
    # 允许的图片分类
    ALLOWED_CATEGORIES = ["全部", "旅行记忆", "约会时光", "庆祝时刻", "日常生活"]
    
    @staticmethod
    def get_all_images(db: Session) -> List[GalleryImage]:
        """获取所有画廊图片"""
        return db.query(GalleryImage).order_by(GalleryImage.id.desc()).all()
    
    @staticmethod
    def get_image_by_id(db: Session, image_id: int) -> GalleryImage:
        """根据ID获取画廊图片"""
        image = db.query(GalleryImage).filter(GalleryImage.id == image_id).first()
        if not image:
            raise NotFoundException(f"图片 {image_id} 未找到")
        return image
    
    @staticmethod
    def get_images_by_category(db: Session, category: str) -> List[GalleryImage]:
        """根据分类获取画廊图片"""
        # 验证分类
        if category and category != "全部" and category not in GalleryService.ALLOWED_CATEGORIES:
            raise ValidationError(f"无效的分类，允许的分类有: {', '.join(GalleryService.ALLOWED_CATEGORIES)}")
        
        query = db.query(GalleryImage)
        if category and category != "全部":
            query = query.filter(GalleryImage.category == category)
        
        return query.order_by(GalleryImage.id.desc()).all()
    
    @staticmethod
    def get_all_categories(db: Session) -> List[str]:
        """获取所有可用的图片分类"""
        # 使用预定义的分类列表，确保一致性
        return GalleryService.ALLOWED_CATEGORIES
    
    @staticmethod
    def create_image(db: Session, image_data: GalleryImageCreate) -> GalleryImage:
        """创建新的画廊图片"""
        # 验证图片URL
        if not validate_url(image_data.image_url):
            raise ValidationError("无效的图片URL格式")
        
        # 验证分类
        if image_data.category not in GalleryService.ALLOWED_CATEGORIES:
            raise ValidationError(f"无效的分类，允许的分类有: {', '.join(GalleryService.ALLOWED_CATEGORIES)}")
        
        # 清理字符串字段
        cleaned_data = {
            "image_url": sanitize_string(image_data.image_url),
            "title": sanitize_string(image_data.title),
            "category": image_data.category
        }
        
        # 创建新的图片记录
        db_image = GalleryImage(**cleaned_data)
        db.add(db_image)
        db.commit()
        db.refresh(db_image)
        return db_image
    
    @staticmethod
    def update_image(
        db: Session, 
        image_id: int, 
        image_data: GalleryImageUpdate
    ) -> GalleryImage:
        """更新画廊图片"""
        # 获取现有图片
        db_image = GalleryService.get_image_by_id(db, image_id)
        
        # 准备更新数据
        update_data = image_data.model_dump(exclude_unset=True)
        
        # 验证图片URL（如果提供）
        if "image_url" in update_data and not validate_url(update_data["image_url"]):
            raise ValidationError("无效的图片URL格式")
        
        # 验证分类（如果提供）
        if "category" in update_data and update_data["category"] not in GalleryService.ALLOWED_CATEGORIES:
            raise ValidationError(f"无效的分类，允许的分类有: {', '.join(GalleryService.ALLOWED_CATEGORIES)}")
        
        # 清理字符串字段
        if "image_url" in update_data:
            update_data["image_url"] = sanitize_string(update_data["image_url"])
        if "title" in update_data:
            update_data["title"] = sanitize_string(update_data["title"])
        
        # 更新字段
        for field, value in update_data.items():
            setattr(db_image, field, value)
        
        db.commit()
        db.refresh(db_image)
        return db_image
    
    @staticmethod
    def delete_image(db: Session, image_id: int) -> bool:
        """删除画廊图片"""
        # 获取现有图片
        db_image = GalleryService.get_image_by_id(db, image_id)
        
        # 删除图片
        db.delete(db_image)
        db.commit()
        return True
