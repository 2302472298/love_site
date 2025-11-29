from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from ..models import StoryTimeline
from ..schemas import StoryTimelineCreate, StoryTimelineResponse, StoryTimelineUpdate

router = APIRouter()


@router.get("/", response_model=List[StoryTimelineResponse], summary="获取所有故事时间线", description="获取系统中所有的故事时间线，按日期降序排列")
def get_story_timelines(db: Session = Depends(get_db)):
    """
    获取所有故事时间线项目
    
    Args:
        db: 数据库会话依赖
    
    Returns:
        List[StoryTimelineResponse]: 故事时间线列表，按日期降序排列
    """
    timelines = db.query(StoryTimeline).order_by(StoryTimeline.date.desc()).all()
    return timelines


@router.get("/{timeline_id}", response_model=StoryTimelineResponse, summary="获取单个故事时间线", description="根据ID获取特定的故事时间线详情")
def get_story_timeline(timeline_id: int, db: Session = Depends(get_db)):
    """
    获取单个故事时间线详情
    
    Args:
        timeline_id: 时间线项目的唯一标识符
        db: 数据库会话依赖
    
    Returns:
        StoryTimelineResponse: 时间线项目的详细信息
    
    Raises:
        HTTPException: 当时间线项目不存在时返回404错误
    """
    timeline = db.query(StoryTimeline).filter(StoryTimeline.id == timeline_id).first()
    if not timeline:
        raise HTTPException(status_code=404, detail="时间线项目未找到")
    return timeline


@router.post("/", response_model=StoryTimelineResponse)
def create_story_timeline(timeline: StoryTimelineCreate, db: Session = Depends(get_db)):
    """创建新的故事时间线项目"""
    # 验证side字段
    if timeline.side not in ["left", "right"]:
        raise HTTPException(status_code=400, detail="side字段只能是'left'或'right'")
    
    db_timeline = StoryTimeline(**timeline.model_dump())
    db.add(db_timeline)
    db.commit()
    db.refresh(db_timeline)
    return db_timeline


@router.put("/{timeline_id}", response_model=StoryTimelineResponse)
def update_story_timeline(timeline_id: int, timeline: StoryTimelineUpdate, db: Session = Depends(get_db)):
    """更新故事时间线项目"""
    db_timeline = db.query(StoryTimeline).filter(StoryTimeline.id == timeline_id).first()
    if not db_timeline:
        raise HTTPException(status_code=404, detail="时间线项目未找到")
    
    # 验证side字段（如果提供）
    if timeline.side is not None and timeline.side not in ["left", "right"]:
        raise HTTPException(status_code=400, detail="side字段只能是'left'或'right'")
    
    # 更新字段
    update_data = timeline.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_timeline, field, value)
    
    db.commit()
    db.refresh(db_timeline)
    return db_timeline


@router.delete("/{timeline_id}")
def delete_story_timeline(timeline_id: int, db: Session = Depends(get_db)):
    """删除故事时间线项目"""
    db_timeline = db.query(StoryTimeline).filter(StoryTimeline.id == timeline_id).first()
    if not db_timeline:
        raise HTTPException(status_code=404, detail="时间线项目未找到")
    
    db.delete(db_timeline)
    db.commit()
    return {"message": "时间线项目已成功删除"}
