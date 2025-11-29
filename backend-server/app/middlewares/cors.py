from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from ..config import settings


def setup_cors(app: FastAPI):
    """
    设置CORS中间件，允许前端跨域请求
    
    根据配置文件中的设置，配置允许的源、方法、头部等
    """
    # 配置CORS中间件
    app.add_middleware(
        CORSMiddleware,
        # 允许的源列表
        allow_origins=settings.CORS_ORIGINS,
        # 允许凭证（cookies等）
        allow_credentials=settings.CORS_ALLOW_CREDENTIALS,
        # 允许的HTTP方法
        allow_methods=settings.CORS_ALLOW_METHODS,
        # 允许的HTTP头部
        allow_headers=settings.CORS_ALLOW_HEADERS,
        # 允许暴露的响应头部
        expose_headers=settings.CORS_EXPOSE_HEADERS,
        # 预检请求的缓存时间（秒）
        max_age=settings.CORS_MAX_AGE
    )
    
    # 记录CORS配置信息
    print("CORS配置已加载:")
    print(f"允许的源: {settings.CORS_ORIGINS}")
    print(f"允许凭证: {settings.CORS_ALLOW_CREDENTIALS}")
    print(f"允许方法: {settings.CORS_ALLOW_METHODS}")
