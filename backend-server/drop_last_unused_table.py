#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
删除最后一个未使用的表
删除gallery_categories表，该表没有记录且不在需要的表列表中
"""

from sqlalchemy import create_engine, text
from app.config import settings

def main():
    print(f"连接到数据库: {settings.DATABASE_URL}")
    
    # 需要删除的最后一个未使用表
    unused_table = 'gallery_categories'
    
    try:
        # 创建数据库引擎
        engine = create_engine(settings.DATABASE_URL)
        
        with engine.connect() as connection:
            # 开始事务
            trans = connection.begin()
            
            try:
                # 检查表是否存在
                check_query = text(f"SHOW TABLES LIKE '{unused_table}'")
                result = connection.execute(check_query)
                if result.fetchone():
                    # 表存在，执行删除
                    drop_query = text(f"DROP TABLE {unused_table}")
                    connection.execute(drop_query)
                    print(f"已删除未使用的表: {unused_table}")
                else:
                    print(f"表不存在: {unused_table}")
                
                # 提交事务
                trans.commit()
                print("\n未使用的表已成功删除！")
                
            except Exception as e:
                # 发生错误，回滚事务
                trans.rollback()
                print(f"删除表时出错: {e}")
                raise
    
    except Exception as e:
        print(f"操作数据库时出错: {e}")

if __name__ == "__main__":
    main()