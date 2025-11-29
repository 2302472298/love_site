from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from ..models import Countdown
from ..schemas import CountdownCreate, CountdownResponse, CountdownUpdate

router = APIRouter()


@router.get("/", response_model=List[CountdownResponse], summary="获取倒计时列表", description="返回所有重要日期倒计时项目")
def get_countdowns(db: Session = Depends(get_db)):
    """
    获取所有重要日期倒计时项目
    
    Args:
        db: 数据库会话依赖
    
    Returns:
        List[CountdownResponse]: 所有倒计时项目的列表，包含天数计算等信息
    """
    countdowns = db.query(Countdown).all()
    return countdowns


@router.get("/{countdown_id}", response_model=CountdownResponse, summary="获取单个倒计时详情", description="根据ID获取特定的倒计时项目详细信息")
def get_countdown(countdown_id: int, db: Session = Depends(get_db)):
    """
    获取单个重要日期倒计时详情
    
    Args:
        countdown_id: 倒计时项目的唯一标识符
        db: 数据库会话依赖
    
    Returns:
        CountdownResponse: 倒计时项目的详细信息，包含名称、日期和剩余天数
    
    Raises:
        HTTPException: 当倒计时项目不存在时返回404错误
    """
    countdown = db.query(Countdown).filter(Countdown.id == countdown_id).first()
    if not countdown:
        raise HTTPException(status_code=404, detail="倒计时项目未找到")
    return countdown


@router.post("/", response_model=CountdownResponse, summary="创建新倒计时", description="添加新的重要日期倒计时项目")
def create_countdown(countdown: CountdownCreate, db: Session = Depends(get_db)):
    """
    创建新的重要日期倒计时项目
    
    Args:
        countdown: 包含倒计时信息的请求体
        db: 数据库会话依赖
    
    Returns:
        CountdownResponse: 新创建的倒计时项目信息，包含自动生成的ID和计算的剩余天数
    """
    # 可以添加日期格式验证
    db_countdown = Countdown(**countdown.model_dump())
    db.add(db_countdown)
    db.commit()
    db.refresh(db_countdown)
    return db_countdown


@router.put("/{countdown_id}", response_model=CountdownResponse, summary="更新倒计时信息", description="更新指定ID的倒计时项目信息")
def update_countdown(countdown_id: int, countdown: CountdownUpdate, db: Session = Depends(get_db)):
    """
    更新重要日期倒计时信息
    
    Args:
        countdown_id: 要更新的倒计时项目ID
        countdown: 包含更新字段的请求体
        db: 数据库会话依赖
    
    Returns:
        CountdownResponse: 更新后的倒计时项目信息
    
    Raises:
        HTTPException: 当倒计时项目不存在时返回404错误
    """
    db_countdown = db.query(Countdown).filter(Countdown.id == countdown_id).first()
    if not db_countdown:
        raise HTTPException(status_code=404, detail="倒计时项目未找到")
    
    # 更新字段
    update_data = countdown.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_countdown, field, value)
    
    db.commit()
    db.refresh(db_countdown)
    return db_countdown


@router.delete("/{countdown_id}", summary="删除倒计时", description="删除指定ID的倒计时项目")
def delete_countdown(countdown_id: int, db: Session = Depends(get_db)):
    """
    删除重要日期倒计时项目
    
    Args:
        countdown_id: 要删除的倒计时项目ID
        db: 数据库会话依赖
    
    Returns:
        dict: 包含删除成功消息的字典
    
    Raises:
        HTTPException: 当倒计时项目不存在时返回404错误
    """
    db_countdown = db.query(Countdown).filter(Countdown.id == countdown_id).first()
    if not db_countdown:
        raise HTTPException(status_code=404, detail="倒计时项目未找到")
    
    db.delete(db_countdown)
    db.commit()
    return {"message": "倒计时项目已成功删除"}
