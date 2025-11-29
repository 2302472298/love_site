#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
检查important_dates表的详细结构
"""

from sqlalchemy import create_engine, inspect
from app.config import settings

def main():
    print(f"连接到数据库: {settings.DATABASE_URL}")
    
    try:
        engine = create_engine(settings.DATABASE_URL)
        inspector = inspect(engine)
        
        # 获取表的列信息
        columns = inspector.get_columns('important_dates')
        
        print("\nimportant_dates表的列信息:")
        print("列名 -> 类型 -> 是否可为空 -> 默认值")
        print("---------------------------------------------------------")
        
        for column in columns:
            nullable = 'NULL' if column['nullable'] else 'NOT NULL'
            default = str(column['default']) if column['default'] else 'None'
            print(f"{column['name']} -> {column['type']} -> {nullable} -> {default}")
        
        print("\n请根据以上信息修正SQL插入语句中的列名")
        
    except Exception as e:
        print(f"查询表结构时出错: {e}")

if __name__ == "__main__":
    main()