from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from ..models import Moment
from ..schemas import MomentCreate, MomentUpdate, MomentResponse
from ..errors.exceptions import NotFoundException

router = APIRouter(prefix="/api/moments", tags=["moments"])


@router.get("", response_model=List[MomentResponse], summary="获取所有甜蜜瞬间", 
         description="获取系统中所有的甜蜜瞬间，按ID降序排列（最新的在前）")
def get_moments(db: Session = Depends(get_db)):
    """
    获取所有甜蜜瞬间
    
    - **返回值**: 甜蜜瞬间列表，包含每个瞬间的完整信息
    """
    moments = db.query(Moment).order_by(Moment.id.desc()).all()
    return moments


@router.get("/{moment_id}", response_model=MomentResponse, summary="获取单个甜蜜瞬间",
         description="根据瞬间ID获取特定的甜蜜瞬间详情")
def get_moment(moment_id: int, db: Session = Depends(get_db)):
    """
    根据ID获取甜蜜瞬间
    
    - **moment_id**: 瞬间ID（必需）
    - **返回值**: 甜蜜瞬间详情
    - **错误**: 404 - 当瞬间不存在时
    """
    moment = db.query(Moment).filter(Moment.id == moment_id).first()
    if not moment:
        raise NotFoundException(f"甜蜜瞬间 {moment_id} 未找到")
    return moment


@router.post("", response_model=MomentResponse, status_code=201, summary="创建甜蜜瞬间",
         description="创建一个新的甜蜜瞬间记录，用于保存和展示恋爱中的美好照片和回忆")
def create_moment(moment: MomentCreate, db: Session = Depends(get_db)):
    """
    创建新的甜蜜瞬间
    
    - **请求体**: 包含瞬间的标题、描述、图片URL、日期和宽高比
    - **返回值**: 新创建的瞬间详情，包含自动生成的ID和时间戳
    - **错误**: 400 - 当图片URL格式无效时
    - **错误**: 422 - 当请求数据格式不正确时
    """
    db_moment = Moment(**moment.model_dump())
    db.add(db_moment)
    db.commit()
    db.refresh(db_moment)
    return db_moment


@router.put("/{moment_id}", response_model=MomentResponse, summary="更新甜蜜瞬间",
         description="更新指定ID的甜蜜瞬间信息，仅更新提供的字段")
def update_moment(moment_id: int, moment: MomentUpdate, db: Session = Depends(get_db)):
    """
    更新甜蜜瞬间
    
    - **moment_id**: 瞬间ID（必需）
    - **请求体**: 包含需要更新的字段
    - **返回值**: 更新后的瞬间详情
    - **错误**: 404 - 当瞬间不存在时
    - **错误**: 400 - 当图片URL格式无效时
    - **错误**: 422 - 当请求数据格式不正确时
    """
    db_moment = db.query(Moment).filter(Moment.id == moment_id).first()
    if not db_moment:
        raise NotFoundException(f"甜蜜瞬间 {moment_id} 未找到")
    
    update_data = moment.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_moment, field, value)
    
    db.commit()
    db.refresh(db_moment)
    return db_moment


@router.delete("/{moment_id}", status_code=204, summary="删除甜蜜瞬间",
         description="从系统中删除指定ID的甜蜜瞬间")
def delete_moment(moment_id: int, db: Session = Depends(get_db)):
    """
    删除甜蜜瞬间
    
    - **moment_id**: 瞬间ID（必需）
    - **返回值**: 无内容（204 No Content）
    - **错误**: 404 - 当瞬间不存在时
    """
    db_moment = db.query(Moment).filter(Moment.id == moment_id).first()
    if not db_moment:
        raise NotFoundException(f"甜蜜瞬间 {moment_id} 未找到")
    
    db.delete(db_moment)
    db.commit()
    return None