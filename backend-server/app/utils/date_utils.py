from datetime import datetime, date, timedelta
from typing import Optional, Tuple


def format_date(dt: datetime, format: str = "%Y-%m-%d") -> str:
    """
    格式化日期时间对象
    
    Args:
        dt: datetime对象
        format: 格式化字符串，默认为"%Y-%m-%d"
    
    Returns:
        格式化后的日期字符串
    """
    if dt is None:
        return ""
    return dt.strftime(format)


def parse_date(date_str: str, format: str = "%Y-%m-%d") -> Optional[date]:
    """
    解析日期字符串为date对象
    
    Args:
        date_str: 日期字符串
        format: 格式化字符串，默认为"%Y-%m-%d"
    
    Returns:
        date对象，如果解析失败则返回None
    """
    if not date_str:
        return None
    
    try:
        return datetime.strptime(date_str, format).date()
    except ValueError:
        return None


def get_time_difference(target_date: date) -> Tuple[int, int, int]:
    """
    计算当前日期到目标日期的时间差（年、月、日）
    
    Args:
        target_date: 目标日期
    
    Returns:
        包含年、月、日的元组
    """
    current_date = date.today()
    
    # 计算年月日差
    years = target_date.year - current_date.year
    months = target_date.month - current_date.month
    days = target_date.day - current_date.day
    
    # 调整负数情况
    if days < 0:
        months -= 1
        # 计算上个月的天数
        if current_date.month == 1:
            prev_month = 12
            prev_year = current_date.year - 1
        else:
            prev_month = current_date.month - 1
            prev_year = current_date.year
        
        # 计算上个月的天数
        if prev_month in [4, 6, 9, 11]:
            prev_month_days = 30
        elif prev_month == 2:
            # 检查是否为闰年
            if (prev_year % 4 == 0 and prev_year % 100 != 0) or (prev_year % 400 == 0):
                prev_month_days = 29
            else:
                prev_month_days = 28
        else:
            prev_month_days = 31
        
        days += prev_month_days
    
    if months < 0:
        years -= 1
        months += 12
    
    return years, months, days


def is_valid_date(date_str: str, format: str = "%Y-%m-%d") -> bool:
    """
    检查日期字符串是否有效
    
    Args:
        date_str: 日期字符串
        format: 格式化字符串
    
    Returns:
        日期是否有效的布尔值
    """
    try:
        datetime.strptime(date_str, format)
        return True
    except ValueError:
        return False


def get_relative_time(dt: datetime) -> str:
    """
    获取相对时间描述（如：3天前、2小时前）
    
    Args:
        dt: datetime对象
    
    Returns:
        相对时间描述字符串
    """
    now = datetime.now()
    diff = now - dt
    
    seconds = diff.total_seconds()
    
    if seconds < 60:
        return "刚刚"
    elif seconds < 3600:
        minutes = int(seconds / 60)
        return f"{minutes}分钟前"
    elif seconds < 86400:
        hours = int(seconds / 3600)
        return f"{hours}小时前"
    elif seconds < 604800:
        days = int(seconds / 86400)
        return f"{days}天前"
    elif seconds < 2592000:
        weeks = int(seconds / 604800)
        return f"{weeks}周前"
    elif seconds < 31536000:
        months = int(seconds / 2592000)
        return f"{months}个月前"
    else:
        years = int(seconds / 31536000)
        return f"{years}年前"
