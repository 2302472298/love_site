from app.database import Base, engine
from app.models import story, moment, gallery, countdown, likes, message

# 创建所有表
print("开始创建数据库表...")
Base.metadata.create_all(bind=engine)
print("数据库表创建完成！")
