from fastapi import FastAPI
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import logging

# 导入配置
from .config import settings

# 导入数据库设置
from .database import Base, engine

# 导入路由
from .routes import api_router

# 导入错误处理
from .errors import setup_error_handlers

# 导入中间件
from .middlewares.logger import LoggingMiddleware
from .middlewares.request_validator import RequestValidationMiddleware
from .middlewares.cors import setup_cors

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    # 启动时执行
    logger.info("正在初始化数据库...")
    # 创建数据库表（如果不存在）
    Base.metadata.create_all(bind=engine)
    logger.info("数据库初始化完成")
    logger.info(f"应用 {settings.APP_NAME} v{settings.APP_VERSION} 启动中...")
    
    yield
    
    # 关闭时执行
    logger.info(f"应用 {settings.APP_NAME} 正在关闭...")


# 创建FastAPI应用实例
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
    lifespan=lifespan,
    description="爱情网站后端API，提供故事时间线、甜蜜瞬间、记忆画廊和重要日期倒计时等功能"
)


# 设置CORS中间件
setup_cors(app)

# 添加自定义中间件
app.add_middleware(LoggingMiddleware)
app.add_middleware(RequestValidationMiddleware)

# 设置错误处理器
setup_error_handlers(app)

# 注册路由
app.include_router(api_router)


# 根路径
@app.get("/")
def read_root():
    """API根路径，提供基本信息"""
    return {
        "message": "Welcome to Love Site API",
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "redoc": "/redoc"
    }


# 健康检查端点
@app.get("/health")
def health_check():
    """健康检查端点"""
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION
    }


# 应用信息端点
@app.get("/info")
def app_info():
    """应用信息端点"""
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "debug": settings.DEBUG,
        "description": "爱情网站后端API服务"
    }
