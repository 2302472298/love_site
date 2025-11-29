#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试MySQL数据库连接
"""

from sqlalchemy import create_engine
from app.config import settings

print("开始测试MySQL数据库连接...")
print(f"连接字符串: {settings.DATABASE_URL}")

try:
    # 创建数据库引擎
    engine = create_engine(settings.DATABASE_URL)
    
    # 尝试连接
    with engine.connect() as connection:
        print("✅ 成功连接到MySQL数据库！")
        
        # 获取数据库信息
        result = connection.execute("SELECT DATABASE() as db_name")
        db_name = result.fetchone()[0]
        print(f"当前连接的数据库: {db_name}")
        
        # 列出数据库中的表
        print("\n数据库中的表:")
        result = connection.execute("SHOW TABLES")
        tables = result.fetchall()
        if tables:
            for table in tables:
                print(f"- {table[0]}")
        else:
            print("没有找到表")
            
        # 检查是否有测试数据
        print("\n测试数据检查:")
        try:
            result = connection.execute("SELECT COUNT(*) FROM story_timelines")
            story_count = result.fetchone()[0]
            print(f"故事时间线记录数: {story_count}")
        except Exception as e:
            print(f"无法查询story_timelines表: {e}")
            
except Exception as e:
    print(f"❌ 连接MySQL数据库失败: {e}")

print("\n测试完成")