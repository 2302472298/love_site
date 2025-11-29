import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import get_db
from app.models import Base

# 创建一个内存数据库用于测试
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}  # SQLite 特定配置
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="module")
def test_db():
    # 创建所有表
    Base.metadata.create_all(bind=engine)
    
    # 创建一个会话
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        # 测试结束后删除所有表
        Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="module")
def client(test_db):
    # 覆盖依赖项，使用测试数据库
    def override_get_db():
        try:
            yield test_db
        finally:
            test_db.close()
    
    # 应用依赖项覆盖
    app.dependency_overrides[get_db] = override_get_db
    
    # 创建测试客户端
    with TestClient(app) as c:
        yield c
    
    # 恢复原始依赖项
    app.dependency_overrides.clear()


def create_test_moment(db):
    """创建测试用的甜蜜瞬间"""
    from app.models import Moment
    
    test_moment = Moment(
        title="测试瞬间",
        description="这是一个测试用的甜蜜瞬间",
        image_url="https://example.com/test.jpg",
        date="2024-01-01",
        aspect_ratio="16:9"
    )
    
    db.add(test_moment)
    db.commit()
    db.refresh(test_moment)
    return test_moment


def create_test_timeline(db):
    """创建测试用的时间线"""
    from app.models import StoryTimeline
    
    test_timeline = StoryTimeline(
        title="测试时间线",
        description="这是一个测试用的故事时间线",
        date="2024-01-01"
    )
    
    db.add(test_timeline)
    db.commit()
    db.refresh(test_timeline)
    return test_timeline


def create_test_countdown(db):
    """创建测试用的倒计时"""
    from app.models import Countdown
    
    test_countdown = Countdown(
        title="测试倒计时",
        description="这是一个测试用的倒计时",
        date="2024-12-31"
    )
    
    db.add(test_countdown)
    db.commit()
    db.refresh(test_countdown)
    return test_countdown


def create_test_gallery_image(db):
    """创建测试用的画廊图片"""
    from app.models import GalleryImage
    
    test_image = GalleryImage(
        title="测试图片",
        image_url="https://example.com/gallery.jpg",
        category="日常生活"
    )
    
    db.add(test_image)
    db.commit()
    db.refresh(test_image)
    return test_image
