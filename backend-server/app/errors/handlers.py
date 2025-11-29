from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import SQLAlchemyError
import logging

from .exceptions import NotFoundException, ValidationError, DatabaseError

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def setup_error_handlers(app: FastAPI):
    """设置全局错误处理器"""
    
    @app.exception_handler(NotFoundException)
    async def not_found_exception_handler(request: Request, exc: NotFoundException):
        logger.error(f"Not Found: {exc.detail}")
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": "Not Found",
                "detail": exc.detail,
                "path": str(request.url.path)
            }
        )
    
    @app.exception_handler(ValidationError)
    async def validation_error_handler(request: Request, exc: ValidationError):
        logger.error(f"Validation Error: {exc.detail}")
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": "Validation Error",
                "detail": exc.detail,
                "path": str(request.url.path)
            }
        )
    
    @app.exception_handler(DatabaseError)
    async def database_error_handler(request: Request, exc: DatabaseError):
        logger.error(f"Database Error: {exc.detail}")
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": "Database Error",
                "detail": exc.detail,
                "path": str(request.url.path)
            }
        )
    
    @app.exception_handler(RequestValidationError)
    async def request_validation_error_handler(request: Request, exc: RequestValidationError):
        logger.error(f"Request Validation Error: {exc.errors()}")
        
        # 格式化验证错误消息
        errors = []
        for error in exc.errors():
            field = ".".join(str(loc) for loc in error["loc"])
            msg = error["msg"]
            errors.append(f"{field}: {msg}")
        
        return JSONResponse(
            status_code=400,
            content={
                "error": "Validation Error",
                "detail": "请求数据格式错误",
                "errors": errors,
                "path": str(request.url.path)
            }
        )
    
    @app.exception_handler(SQLAlchemyError)
    async def sqlalchemy_error_handler(request: Request, exc: SQLAlchemyError):
        logger.error(f"SQLAlchemy Error: {str(exc)}")
        return JSONResponse(
            status_code=500,
            content={
                "error": "Database Error",
                "detail": "数据库操作失败，请稍后再试",
                "path": str(request.url.path)
            }
        )
    
    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception):
        logger.error(f"Unexpected Error: {str(exc)}", exc_info=True)
        return JSONResponse(
            status_code=500,
            content={
                "error": "Internal Server Error",
                "detail": "服务器内部错误，请稍后再试",
                "path": str(request.url.path)
            }
        )
