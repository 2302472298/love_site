from sqlalchemy import inspect
from app.database import engine

# 创建一个检查器来查看数据库结构
inspector = inspect(engine)

# 获取所有表名
all_tables = inspector.get_table_names()

# 定义我们需要保留的表名（根据模型定义）
required_tables = [
    'countdowns',       # Countdown模型的表
    'gallery_images',   # GalleryImage模型的表
    'moments',          # Moment模型的表
    'story_timelines'   # StoryTimeline模型的表
]

# 找出需要删除的表
unused_tables = [table for table in all_tables if table not in required_tables]

print(f"数据库中所有表: {all_tables}")
print(f"需要保留的表: {required_tables}")
print(f"需要删除的表: {unused_tables}")

# 如果有需要删除的表
if unused_tables:
    print("\n开始删除无关表...")
    # 使用SQLAlchemy的核心API来执行删除操作
    from sqlalchemy import text
    
    with engine.connect() as conn:
        for table in unused_tables:
            try:
                # 执行删除表的SQL语句
                conn.execute(text(f"DROP TABLE IF EXISTS {table}"))
                conn.commit()
                print(f"已成功删除表: {table}")
            except Exception as e:
                print(f"删除表 {table} 时出错: {e}")
                conn.rollback()
    
    print("\n清理完成!")
else:
    print("\n没有发现需要删除的无关表。")
