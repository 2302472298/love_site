from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
import logging
import json

logger = logging.getLogger("request_validator")


class RequestValidationMiddleware(BaseHTTPMiddleware):
    """请求验证中间件，对请求进行基本验证"""
    
    # 定义允许的内容类型
    ALLOWED_CONTENT_TYPES = [
        "application/json",
        "multipart/form-data",
        "application/x-www-form-urlencoded"
    ]
    
    # 定义需要JSON验证的路径
    JSON_VALIDATION_PATHS = [
        "/api/timelines",
        "/api/moments",
        "/api/gallery",
        "/api/countdowns"
    ]
    
    async def dispatch(self, request: Request, call_next):
        # 1. 检查请求方法和路径
        if request.method in ["POST", "PUT"] and self._should_validate_json(request):
            # 2. 检查Content-Type头
            content_type = request.headers.get("Content-Type", "")
            
            # 检查是否包含允许的内容类型
            if not any(allowed_type in content_type for allowed_type in self.ALLOWED_CONTENT_TYPES):
                logger.warning(f"Invalid Content-Type: {content_type}")
                return JSONResponse(
                    status_code=415,
                    content={
                        "error": "Unsupported Media Type",
                        "detail": "不支持的内容类型，请使用JSON格式",
                        "path": str(request.url.path)
                    }
                )
            
            # 3. 如果是JSON内容，尝试验证JSON格式
            if "application/json" in content_type and request.method in ["POST", "PUT"]:
                try:
                    # 读取请求体
                    body = await request.body()
                    if body:
                        # 尝试解析JSON
                        json.loads(body)
                        # 重新设置请求体，因为body()方法只能读取一次
                        request._body = body
                except json.JSONDecodeError as e:
                    logger.warning(f"Invalid JSON: {str(e)}")
                    return JSONResponse(
                        status_code=400,
                        content={
                            "error": "Invalid JSON",
                            "detail": f"JSON格式错误: {str(e)}",
                            "path": str(request.url.path)
                        }
                    )
        
        # 继续处理请求
        return await call_next(request)
    
    def _should_validate_json(self, request: Request) -> bool:
        """检查是否应该验证JSON格式"""
        path = str(request.url.path)
        # 检查路径是否以需要验证的路径开头
        return any(path.startswith(valid_path) for valid_path in self.JSON_VALIDATION_PATHS)
