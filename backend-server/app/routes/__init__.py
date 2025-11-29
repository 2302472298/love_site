from fastapi import APIRouter

from .story import router as story_router
from .moment import router as moment_router
from .gallery import router as gallery_router
from .countdown import router as countdown_router
from .message import router as message_router
from .likes import router as likes_router
from .share import router as share_router

# 创建主路由
api_router = APIRouter(prefix="/api")

# 包含各个模块的路由
api_router.include_router(story_router, prefix="/stories", tags=["stories"])
api_router.include_router(moment_router, prefix="/moments", tags=["moments"])
api_router.include_router(gallery_router, prefix="/gallery", tags=["gallery"])
api_router.include_router(countdown_router, prefix="/countdowns", tags=["countdowns"])
api_router.include_router(message_router, prefix="/messages", tags=["messages"])
api_router.include_router(likes_router, prefix="/likes", tags=["likes"])
api_router.include_router(share_router, prefix="/share", tags=["share"])

__all__ = ["api_router"]
