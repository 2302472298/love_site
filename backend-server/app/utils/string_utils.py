import re
import html
from typing import Optional


def sanitize_string(text: Optional[str]) -> str:
    """
    清理和转义字符串，防止XSS攻击
    
    Args:
        text: 输入字符串
    
    Returns:
        清理后的安全字符串
    """
    if text is None:
        return ""
    
    # 转义HTML特殊字符
    sanitized = html.escape(text)
    
    # 移除多余的空白字符
    sanitized = re.sub(r'\s+', ' ', sanitized).strip()
    
    # 限制字符串长度
    if len(sanitized) > 1000:
        sanitized = sanitized[:1000] + "..."
    
    return sanitized


def validate_url(url: str) -> bool:
    """
    验证URL格式是否有效
    
    Args:
        url: 待验证的URL字符串
    
    Returns:
        URL是否有效的布尔值
    """
    if not url:
        return False
    
    # URL验证正则表达式
    url_pattern = re.compile(
        r'^(https?:\/\/)?'  # 协议
        r'((([a-z\d]([a-z\d-]*[a-z\d])*)\.)+[a-z]{2,}|'  # 域名
        r'((\d{1,3}\.){3}\d{1,3}))'  # IP地址
        r'(\:\d+)?'  # 端口
        r'(\/[-a-z\d%_.~+]*)*'  # 路径
        r'(\?[;&a-z\d%_.~+=-]*)?'  # 查询参数
        r'(\#[-a-z\d_]*)?$',  # 片段
        re.IGNORECASE
    )
    
    return bool(url_pattern.match(url))


def truncate_string(text: str, max_length: int, suffix: str = "...") -> str:
    """
    截断字符串到指定长度
    
    Args:
        text: 输入字符串
        max_length: 最大长度
        suffix: 截断后缀
    
    Returns:
        截断后的字符串
    """
    if not text:
        return ""
    
    if len(text) <= max_length:
        return text
    
    return text[:max_length - len(suffix)] + suffix


def is_valid_email(email: str) -> bool:
    """
    验证邮箱格式是否有效
    
    Args:
        email: 待验证的邮箱字符串
    
    Returns:
        邮箱是否有效的布尔值
    """
    if not email:
        return False
    
    # 邮箱验证正则表达式
    email_pattern = re.compile(
        r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    )
    
    return bool(email_pattern.match(email))


def slugify(text: str) -> str:
    """
    将字符串转换为URL友好的slug格式
    
    Args:
        text: 输入字符串
    
    Returns:
        slug格式的字符串
    """
    if not text:
        return ""
    
    # 转小写
    slug = text.lower()
    
    # 移除特殊字符，替换为连字符
    slug = re.sub(r'[^a-z0-9\s-]', '', slug)
    
    # 将空格替换为连字符
    slug = re.sub(r'\s+', '-', slug)
    
    # 移除多余的连字符
    slug = re.sub(r'-+', '-', slug)
    
    # 移除首尾连字符
    slug = slug.strip('-')
    
    return slug


def extract_image_filename(url: str) -> str:
    """
    从图片URL中提取文件名
    
    Args:
        url: 图片URL
    
    Returns:
        文件名
    """
    if not url:
        return ""
    
    # 提取URL中的文件名部分
    filename = url.split('/')[-1]
    
    # 移除查询参数
    filename = filename.split('?')[0]
    
    # 移除锚点
    filename = filename.split('#')[0]
    
    return filename
