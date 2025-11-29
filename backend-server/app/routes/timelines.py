from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from ..models import StoryTimeline
from ..schemas import StoryTimelineCreate, StoryTimelineUpdate, StoryTimelineResponse
from ..errors.exceptions import NotFoundException

router = APIRouter(prefix="/api/timelines", tags=["timelines"])


@router.get("", response_model=List[StoryTimelineResponse], summary="获取所有故事时间线", 
         description="获取系统中所有的故事时间线，按日期降序排列（最新的在前）")
def get_timelines(db: Session = Depends(get_db)):
    """
    获取所有故事时间线
    
    - **返回值**: 故事时间线列表，包含每个时间线的完整信息
    """
    timelines = db.query(StoryTimeline).order_by(StoryTimeline.date.desc()).all()
    return timelines


@router.get("/{timeline_id}", response_model=StoryTimelineResponse, summary="获取单个故事时间线",
         description="根据时间线ID获取特定的故事时间线详情")
def get_timeline(timeline_id: int, db: Session = Depends(get_db)):
    """
    根据ID获取故事时间线
    
    - **timeline_id**: 时间线ID（必需）
    - **返回值**: 故事时间线详情
    - **错误**: 404 - 当时间线不存在时
    """
    timeline = db.query(StoryTimeline).filter(StoryTimeline.id == timeline_id).first()
    if not timeline:
        raise NotFoundException(f"故事时间线 {timeline_id} 未找到")
    return timeline


@router.post("", response_model=StoryTimelineResponse, status_code=201, summary="创建故事时间线",
         description="创建一个新的故事时间线记录，用于记录恋爱中的重要事件")
def create_timeline(timeline: StoryTimelineCreate, db: Session = Depends(get_db)):
    """
    创建新的故事时间线
    
    - **请求体**: 包含时间线的标题、描述和日期
    - **返回值**: 新创建的时间线详情，包含自动生成的ID和时间戳
    - **错误**: 422 - 当请求数据格式不正确时
    """
    db_timeline = StoryTimeline(**timeline.model_dump())
    db.add(db_timeline)
    db.commit()
    db.refresh(db_timeline)
    return db_timeline


@router.put("/{timeline_id}", response_model=StoryTimelineResponse, summary="更新故事时间线",
         description="更新指定ID的故事时间线信息，仅更新提供的字段")
def update_timeline(timeline_id: int, timeline: StoryTimelineUpdate, db: Session = Depends(get_db)):
    """
    更新故事时间线
    
    - **timeline_id**: 时间线ID（必需）
    - **请求体**: 包含需要更新的字段
    - **返回值**: 更新后的时间线详情
    - **错误**: 404 - 当时间线不存在时
    - **错误**: 422 - 当请求数据格式不正确时
    """
    db_timeline = db.query(StoryTimeline).filter(StoryTimeline.id == timeline_id).first()
    if not db_timeline:
        raise NotFoundException(f"故事时间线 {timeline_id} 未找到")
    
    update_data = timeline.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_timeline, field, value)
    
    db.commit()
    db.refresh(db_timeline)
    return db_timeline


@router.delete("/{timeline_id}", status_code=204, summary="删除故事时间线",
         description="从系统中删除指定ID的故事时间线")
def delete_timeline(timeline_id: int, db: Session = Depends(get_db)):
    """
    删除故事时间线
    
    - **timeline_id**: 时间线ID（必需）
    - **返回值**: 无内容（204 No Content）
    - **错误**: 404 - 当时间线不存在时
    """
    db_timeline = db.query(StoryTimeline).filter(StoryTimeline.id == timeline_id).first()
    if not db_timeline:
        raise NotFoundException(f"故事时间线 {timeline_id} 未找到")
    
    db.delete(db_timeline)
    db.commit()
    return None