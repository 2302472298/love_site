from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from ..models import Moment
from ..schemas import MomentCreate, MomentResponse, MomentUpdate

router = APIRouter()


@router.get("/", response_model=List[MomentResponse], summary="获取所有甜蜜瞬间", description="获取系统中所有的甜蜜瞬间，按ID降序排列")
def get_moments(db: Session = Depends(get_db)):
    """
    获取所有甜蜜瞬间
    
    Args:
        db: 数据库会话依赖
    
    Returns:
        List[MomentResponse]: 甜蜜瞬间列表，按ID降序排列（最新的在前）
    """
    moments = db.query(Moment).order_by(Moment.id.desc()).all()
    return moments


@router.get("/{moment_id}", response_model=MomentResponse, summary="获取单个甜蜜瞬间", description="根据ID获取特定的甜蜜瞬间详情")
def get_moment(moment_id: int, db: Session = Depends(get_db)):
    """
    获取单个甜蜜瞬间详情
    
    Args:
        moment_id: 甜蜜瞬间的唯一标识符
        db: 数据库会话依赖
    
    Returns:
        MomentResponse: 甜蜜瞬间的详细信息
    
    Raises:
        HTTPException: 当甜蜜瞬间不存在时返回404错误
    """
    moment = db.query(Moment).filter(Moment.id == moment_id).first()
    if not moment:
        raise HTTPException(status_code=404, detail="甜蜜瞬间未找到")
    return moment


@router.post("/", response_model=MomentResponse)
def create_moment(moment: MomentCreate, db: Session = Depends(get_db)):
    """创建新的甜蜜瞬间"""
    db_moment = Moment(**moment.model_dump())
    db.add(db_moment)
    db.commit()
    db.refresh(db_moment)
    return db_moment


@router.put("/{moment_id}", response_model=MomentResponse)
def update_moment(moment_id: int, moment: MomentUpdate, db: Session = Depends(get_db)):
    """更新甜蜜瞬间"""
    db_moment = db.query(Moment).filter(Moment.id == moment_id).first()
    if not db_moment:
        raise HTTPException(status_code=404, detail="甜蜜瞬间未找到")
    
    # 更新字段
    update_data = moment.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_moment, field, value)
    
    db.commit()
    db.refresh(db_moment)
    return db_moment


@router.delete("/{moment_id}")
def delete_moment(moment_id: int, db: Session = Depends(get_db)):
    """删除甜蜜瞬间"""
    db_moment = db.query(Moment).filter(Moment.id == moment_id).first()
    if not db_moment:
        raise HTTPException(status_code=404, detail="甜蜜瞬间未找到")
    
    db.delete(db_moment)
    db.commit()
    return {"message": "甜蜜瞬间已成功删除"}
