from typing import List
from sqlalchemy.orm import Session
from datetime import datetime

from ..models import Countdown
from ..schemas import CountdownCreate, CountdownUpdate
from ..utils.string_utils import sanitize_string
from ..utils.date_utils import parse_date
from ..errors.exceptions import NotFoundException, ValidationError


class CountdownService:
    """倒计时服务类"""
    
    @staticmethod
    def get_all_countdowns(db: Session) -> List[Countdown]:
        """获取所有倒计时项"""
        return db.query(Countdown).order_by(Countdown.id.desc()).all()
    
    @staticmethod
    def get_countdown_by_id(db: Session, countdown_id: int) -> Countdown:
        """根据ID获取倒计时项"""
        countdown = db.query(Countdown).filter(Countdown.id == countdown_id).first()
        if not countdown:
            raise NotFoundException(f"倒计时项 {countdown_id} 未找到")
        return countdown
    
    @staticmethod
    def create_countdown(db: Session, countdown_data: CountdownCreate) -> Countdown:
        """创建新的倒计时项"""
        # 验证日期格式
        try:
            # 尝试解析日期以验证格式
            parse_date(countdown_data.date)
        except ValueError:
            raise ValidationError("日期格式无效，请使用YYYY-MM-DD格式")
        
        # 清理字符串字段
        cleaned_data = {
            "title": sanitize_string(countdown_data.title),
            "description": sanitize_string(countdown_data.description),
            "date": countdown_data.date
        }
        
        # 创建新的倒计时项
        db_countdown = Countdown(**cleaned_data)
        db.add(db_countdown)
        db.commit()
        db.refresh(db_countdown)
        return db_countdown
    
    @staticmethod
    def update_countdown(
        db: Session, 
        countdown_id: int, 
        countdown_data: CountdownUpdate
    ) -> Countdown:
        """更新倒计时项"""
        # 获取现有倒计时项
        db_countdown = CountdownService.get_countdown_by_id(db, countdown_id)
        
        # 准备更新数据
        update_data = countdown_data.model_dump(exclude_unset=True)
        
        # 验证日期格式（如果提供）
        if "date" in update_data:
            try:
                parse_date(update_data["date"])
            except ValueError:
                raise ValidationError("日期格式无效，请使用YYYY-MM-DD格式")
        
        # 清理字符串字段
        if "title" in update_data:
            update_data["title"] = sanitize_string(update_data["title"])
        if "description" in update_data:
            update_data["description"] = sanitize_string(update_data["description"])
        
        # 更新字段
        for field, value in update_data.items():
            setattr(db_countdown, field, value)
        
        db.commit()
        db.refresh(db_countdown)
        return db_countdown
    
    @staticmethod
    def delete_countdown(db: Session, countdown_id: int) -> bool:
        """删除倒计时项"""
        # 获取现有倒计时项
        db_countdown = CountdownService.get_countdown_by_id(db, countdown_id)
        
        # 删除项目
        db.delete(db_countdown)
        db.commit()
        return True
    
    @staticmethod
    def calculate_countdown_days(target_date: str) -> int:
        """计算距离目标日期的天数"""
        try:
            # 解析目标日期
            target = parse_date(target_date)
            # 获取当前日期
            today = datetime.now().date()
            # 计算天数差
            delta = target - today
            return delta.days
        except ValueError:
            raise ValidationError("日期格式无效，请使用YYYY-MM-DD格式")
