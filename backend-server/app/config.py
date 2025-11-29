from pydantic_settings import BaseSettings
from typing import Optional, List


class Settings(BaseSettings):
    """应用配置设置"""
    # 数据库配置
    DATABASE_URL: str = "mysql+pymysql://root:root@localhost:3306/love_site"
    
    # 应用配置
    APP_NAME: str = "Love Site API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # JWT配置
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # CORS配置
    # 允许的源列表，开发环境可以使用["*"]，生产环境应该设置具体的域名
    CORS_ORIGINS: List[str] = ["*"]
    # 允许的HTTP方法
    CORS_ALLOW_METHODS: List[str] = ["GET", "POST", "PUT", "DELETE", "OPTIONS"]
    # 允许的HTTP头部
    CORS_ALLOW_HEADERS: List[str] = ["*"]
    # 允许暴露的响应头部
    CORS_EXPOSE_HEADERS: List[str] = ["*"]
    # 是否允许凭证（cookies等）
    CORS_ALLOW_CREDENTIALS: bool = True
    # 预检请求的缓存时间（秒）
    CORS_MAX_AGE: int = 86400  # 24小时
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# 创建全局配置实例
settings = Settings()
