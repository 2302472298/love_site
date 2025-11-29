from typing import Any, Dict, Optional, Union, List
from fastapi.responses import JSONResponse
from fastapi import status


def create_response(
    data: Any = None,
    message: str = "操作成功",
    status_code: int = status.HTTP_200_OK,
    meta: Optional[Dict[str, Any]] = None
) -> JSONResponse:
    """
    创建标准化的API响应
    
    Args:
        data: 响应数据
        message: 响应消息
        status_code: HTTP状态码
        meta: 元数据（如分页信息等）
    
    Returns:
        JSONResponse对象
    """
    response_content = {
        "success": 200 <= status_code < 300,
        "message": message,
        "data": data
    }
    
    if meta is not None:
        response_content["meta"] = meta
    
    return JSONResponse(
        status_code=status_code,
        content=response_content
    )


def create_error_response(
    detail: str,
    status_code: int = status.HTTP_400_BAD_REQUEST,
    errors: Optional[List[str]] = None
) -> JSONResponse:
    """
    创建标准化的错误响应
    
    Args:
        detail: 错误详情
        status_code: HTTP状态码
        errors: 错误列表
    
    Returns:
        JSONResponse对象
    """
    response_content = {
        "success": False,
        "error": detail,
        "status_code": status_code
    }
    
    if errors is not None:
        response_content["errors"] = errors
    
    return JSONResponse(
        status_code=status_code,
        content=response_content
    )


def create_paginated_response(
    items: List[Any],
    total: int,
    page: int,
    page_size: int,
    message: str = "获取成功"
) -> JSONResponse:
    """
    创建分页响应
    
    Args:
        items: 当前页的项目列表
        total: 总项目数
        page: 当前页码
        page_size: 每页大小
        message: 响应消息
    
    Returns:
        JSONResponse对象
    """
    # 计算总页数
    total_pages = (total + page_size - 1) // page_size
    
    # 计算是否有上一页和下一页
    has_prev = page > 1
    has_next = page < total_pages
    
    # 计算上一页和下一页的页码
    prev_page = page - 1 if has_prev else None
    next_page = page + 1 if has_next else None
    
    # 构建元数据
    meta = {
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages,
        "has_prev": has_prev,
        "has_next": has_next,
        "prev_page": prev_page,
        "next_page": next_page
    }
    
    return create_response(
        data=items,
        message=message,
        meta=meta
    )


def create_validation_error_response(
    error_messages: List[str]
) -> JSONResponse:
    """
    创建验证错误响应
    
    Args:
        error_messages: 验证错误消息列表
    
    Returns:
        JSONResponse对象
    """
    return create_error_response(
        detail="请求数据验证失败",
        status_code=status.HTTP_400_BAD_REQUEST,
        errors=error_messages
    )


def create_not_found_response(
    resource_name: str,
    resource_id: Optional[Union[str, int]] = None
) -> JSONResponse:
    """
    创建资源未找到响应
    
    Args:
        resource_name: 资源名称
        resource_id: 资源ID（可选）
    
    Returns:
        JSONResponse对象
    """
    if resource_id is not None:
        detail = f"{resource_name} {resource_id} 未找到"
    else:
        detail = f"{resource_name} 未找到"
    
    return create_error_response(
        detail=detail,
        status_code=status.HTTP_404_NOT_FOUND
    )
