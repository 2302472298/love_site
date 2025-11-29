#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
验证数据库表结构脚本
检查数据库中剩余的表，确认只保留了用户需要的表
"""

from sqlalchemy import create_engine, inspect, text
from app.config import settings

def main():
    print(f"连接到数据库: {settings.DATABASE_URL}")
    
    # 用户需要的表
    needed_tables = [
        'story_timeline',    # 故事时间线
        'sweet_moments',     # 甜蜜瞬间
        'memory_gallery',    # 记忆画廊
        'important_dates',   # 重要日期倒计时
        'site_config'        # 站点配置
    ]
    
    try:
        # 创建数据库引擎
        engine = create_engine(settings.DATABASE_URL)
        inspector = inspect(engine)
        
        # 获取数据库中的所有表
        all_tables = inspector.get_table_names()
        
        print(f"\n数据库中的所有表 ({len(all_tables)}):")
        for table in all_tables:
            if table in needed_tables:
                status = "✓ (需要的表)"
            else:
                status = "⚠️ (可能不需要的表)"
            print(f"- {table} {status}")
        
        print("\n各表数据量统计:")
        with engine.connect() as connection:
            for table in all_tables:
                count_query = f"SELECT COUNT(*) FROM {table}"
                result = connection.execute(text(count_query))
                count = result.scalar()
                print(f"- {table}: {count} 条记录")
        
        print("\n验证完成！")
        
    except Exception as e:
        print(f"验证数据库表时出错: {e}")

if __name__ == "__main__":
    main()