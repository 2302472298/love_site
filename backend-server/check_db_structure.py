#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
检查数据库表结构并修正表名不匹配问题
"""

from sqlalchemy import create_engine, inspect
from app.config import settings
from app.database import Base, engine

print("开始检查数据库结构...")
print(f"连接字符串: {settings.DATABASE_URL}")

try:
    # 创建数据库引擎
    engine = create_engine(settings.DATABASE_URL)
    
    # 使用inspect查看数据库中的表
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    
    print(f"\n数据库中的所有表: {tables}")
    
    # 显示每个表的列信息
    print("\n每个表的列结构:")
    for table in tables:
        print(f"\n表名: {table}")
        columns = inspector.get_columns(table)
        for column in columns:
            print(f"  - {column['name']}: {column['type']}")
    
    # 比较模型定义的表名和实际表名
    print("\n模型定义的表名与实际表名比较:")
    print("模型定义表名 -> 数据库中表名")
    print("----------------------------------")
    
    # 创建映射字典，用于更新模型
    table_mapping = {}
    
    # 检查是否需要更新表名映射
    if 'story_timeline' in tables and 'story_timelines' not in tables:
        print("story_timelines -> story_timeline ✓")
        table_mapping['story_timelines'] = 'story_timeline'
    
    if 'sweet_moments' in tables and 'moments' not in tables:
        print("moments -> sweet_moments ✓")
        table_mapping['moments'] = 'sweet_moments'
    
    if 'memory_gallery' in tables and 'gallery_images' not in tables:
        print("gallery_images -> memory_gallery ✓")
        table_mapping['gallery_images'] = 'memory_gallery'
    
    if 'important_dates' in tables and 'countdowns' not in tables:
        print("countdowns -> important_dates ✓")
        table_mapping['countdowns'] = 'important_dates'
    
    if table_mapping:
        print("\n需要更新模型定义中的表名映射。")
        print("请根据以上映射关系更新模型文件。")
    else:
        print("\n表名映射正确，无需更新。")
        
except Exception as e:
    print(f"\n检查数据库结构时出错: {e}")

print("\n检查完成")