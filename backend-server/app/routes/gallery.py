from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from ..database import get_db
from ..models import GalleryImage
from ..schemas import GalleryImageCreate, GalleryImageResponse, GalleryImageUpdate

router = APIRouter()


@router.get("/", response_model=List[GalleryImageResponse], summary="获取画廊图片列表", description="返回所有记忆画廊图片，支持按分类进行筛选")
def get_gallery_images(
    category: Optional[str] = Query(None, description="图片分类，用于筛选特定分类的图片"),
    db: Session = Depends(get_db)
):
    """
    获取所有画廊图片，可选择按分类筛选
    
    Args:
        category: 可选的图片分类筛选参数
        db: 数据库会话依赖
    
    Returns:
        List[GalleryImageResponse]: 图片列表，包含所有符合条件的图片信息
    """
    query = db.query(GalleryImage)
    if category:
        query = query.filter(GalleryImage.category == category)
    images = query.all()
    return images


@router.get("/categories", response_model=List[str], summary="获取图片分类列表", description="返回所有已存在的图片分类名称")
def get_gallery_categories(db: Session = Depends(get_db)):
    """
    获取所有可用的图片分类
    
    Args:
        db: 数据库会话依赖
    
    Returns:
        List[str]: 所有唯一的图片分类名称列表
    """
    categories = db.query(GalleryImage.category).distinct().all()
    return [cat[0] for cat in categories]


@router.get("/{image_id}", response_model=GalleryImageResponse, summary="获取单个图片详情", description="根据ID获取特定的画廊图片详细信息")
def get_gallery_image(image_id: int, db: Session = Depends(get_db)):
    """
    获取单个画廊图片详情
    
    Args:
        image_id: 图片的唯一标识符
        db: 数据库会话依赖
    
    Returns:
        GalleryImageResponse: 图片的详细信息
    
    Raises:
        HTTPException: 当图片不存在时返回404错误
    """
    image = db.query(GalleryImage).filter(GalleryImage.id == image_id).first()
    if not image:
        raise HTTPException(status_code=404, detail="图片未找到")
    return image


@router.post("/", response_model=GalleryImageResponse, summary="创建新图片", description="添加新的记忆画廊图片")
def create_gallery_image(image: GalleryImageCreate, db: Session = Depends(get_db)):
    """
    创建新的画廊图片
    
    Args:
        image: 包含图片信息的请求体
        db: 数据库会话依赖
    
    Returns:
        GalleryImageResponse: 新创建的图片信息，包含自动生成的ID
    """
    db_image = GalleryImage(**image.model_dump())
    db.add(db_image)
    db.commit()
    db.refresh(db_image)
    return db_image


@router.put("/{image_id}", response_model=GalleryImageResponse, summary="更新图片信息", description="更新指定ID的画廊图片信息")
def update_gallery_image(image_id: int, image: GalleryImageUpdate, db: Session = Depends(get_db)):
    """
    更新画廊图片信息
    
    Args:
        image_id: 要更新的图片ID
        image: 包含更新字段的请求体
        db: 数据库会话依赖
    
    Returns:
        GalleryImageResponse: 更新后的图片信息
    
    Raises:
        HTTPException: 当图片不存在时返回404错误
    """
    db_image = db.query(GalleryImage).filter(GalleryImage.id == image_id).first()
    if not db_image:
        raise HTTPException(status_code=404, detail="图片未找到")
    
    # 更新字段
    update_data = image.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_image, field, value)
    
    db.commit()
    db.refresh(db_image)
    return db_image


@router.delete("/{image_id}", summary="删除图片", description="删除指定ID的画廊图片")
def delete_gallery_image(image_id: int, db: Session = Depends(get_db)):
    """
    删除画廊图片
    
    Args:
        image_id: 要删除的图片ID
        db: 数据库会话依赖
    
    Returns:
        dict: 包含删除成功消息的字典
    
    Raises:
        HTTPException: 当图片不存在时返回404错误
    """
    db_image = db.query(GalleryImage).filter(GalleryImage.id == image_id).first()
    if not db_image:
        raise HTTPException(status_code=404, detail="图片未找到")
    
    db.delete(db_image)
    db.commit()
    return {"message": "图片已成功删除"}
