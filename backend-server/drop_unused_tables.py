#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
删除未使用的表脚本
删除模型定义创建但未使用的表：story_timelines, moments, gallery_images, countdowns
"""

from sqlalchemy import create_engine, text
from app.config import settings

def main():
    print(f"连接到数据库: {settings.DATABASE_URL}")
    
    # 需要删除的未使用表
    unused_tables = [
        'story_timelines',  # 未使用，用户使用的是story_timeline
        'moments',          # 未使用，用户使用的是sweet_moments
        'gallery_images',   # 未使用，用户使用的是memory_gallery
        'countdowns'        # 未使用，用户使用的是important_dates
    ]
    
    try:
        # 创建数据库引擎
        engine = create_engine(settings.DATABASE_URL)
        
        with engine.connect() as connection:
            # 开始事务
            trans = connection.begin()
            
            try:
                # 检查并删除每个表
                for table in unused_tables:
                    # 先检查表是否存在
                    check_query = text(f"SHOW TABLES LIKE '{table}'")
                    result = connection.execute(check_query)
                    if result.fetchone():
                        # 表存在，执行删除
                        drop_query = text(f"DROP TABLE {table}")
                        connection.execute(drop_query)
                        print(f"已删除未使用的表: {table}")
                    else:
                        print(f"表不存在: {table}")
                
                # 提交事务
                trans.commit()
                print("\n所有未使用的表已成功删除！")
                
            except Exception as e:
                # 发生错误，回滚事务
                trans.rollback()
                print(f"删除表时出错: {e}")
                raise
    
    except Exception as e:
        print(f"操作数据库时出错: {e}")

if __name__ == "__main__":
    main()