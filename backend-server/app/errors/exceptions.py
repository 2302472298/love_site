from fastapi import HTTPException


class NotFoundException(HTTPException):
    """资源未找到异常"""
    def __init__(self, detail: str = "请求的资源未找到"):
        super().__init__(status_code=404, detail=detail)


class ValidationError(HTTPException):
    """数据验证错误异常"""
    def __init__(self, detail: str = "数据验证失败"):
        super().__init__(status_code=400, detail=detail)


class DatabaseError(HTTPException):
    """数据库操作异常"""
    def __init__(self, detail: str = "数据库操作失败"):
        super().__init__(status_code=500, detail=detail)


class AuthorizationError(HTTPException):
    """授权错误异常"""
    def __init__(self, detail: str = "授权失败"):
        super().__init__(status_code=401, detail=detail)


class ForbiddenError(HTTPException):
    """禁止访问异常"""
    def __init__(self, detail: str = "禁止访问该资源"):
        super().__init__(status_code=403, detail=detail)
