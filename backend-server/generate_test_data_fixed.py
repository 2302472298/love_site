#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成测试数据脚本 - 修复版
直接使用数据库中已存在的表结构（story_timeline, sweet_moments, memory_gallery, important_dates）
"""

import random
from datetime import datetime, timedelta
from sqlalchemy import text
from sqlalchemy.orm import Session

# 导入数据库相关
from app.database import engine, SessionLocal

def generate_random_date(start_year=2022, end_year=2024):
    """生成随机日期字符串，格式为YYYY-MM-DD"""
    start_date = datetime(start_year, 1, 1)
    end_date = datetime(end_year, 12, 31)
    delta = end_date - start_date
    random_days = random.randint(0, delta.days)
    return (start_date + timedelta(days=random_days)).strftime('%Y-%m-%d')

def generate_future_date(days_from_now=30, max_days=365):
    """生成未来日期时间字符串"""
    today = datetime.now()
    random_days = random.randint(days_from_now, max_days)
    return (today + timedelta(days=random_days)).strftime('%Y-%m-%d')

def generate_test_story_timeline(db: Session, count=10):
    """生成故事时间线测试数据（使用story_timeline表）"""
    print(f"正在生成{count}条故事时间线数据（使用story_timeline表）...")
    
    # 可能的故事标题
    titles = [
        '第一次相遇', '第一次约会', '一起看电影', '共同旅行', 
        '生日惊喜', '情人节', '周年纪念', '一起做饭', 
        '爬山', '海边漫步', '游乐园', '看展览', 
        '雨天散步', '第一次牵手', '第一次拥抱', '初吻',
        '见家长', '共同养宠物', '搬到一起', '订婚'
    ]
    
    # 可能的故事描述
    descriptions = [
        '那是一个阳光明媚的日子，我们在咖啡厅偶然相遇。这是我们关系中的重要时刻。',
        '在城市公园，我们一起度过了美好的下午。这是一段美好的回忆。',
        '今天我们决定开始正式交往，这个决定改变了我们的生活。',
        '我们在海边度过了难忘的一天。海浪声仍然历历在目。',
        '这是我们第一次一起旅行，虽然有些紧张，但更多的是期待和兴奋。'
    ]
    
    # 模拟图片URL
    image_urls = [
        "story_1.jpg", "story_2.jpg", "story_3.jpg", "story_4.jpg", "story_5.jpg",
        "story_6.jpg", "story_7.jpg", "story_8.jpg", "story_9.jpg", "story_10.jpg"
    ]
    
    # 使用SQLAlchemy Core直接执行插入
    for i in range(count):
        date = generate_random_date(2022, 2023)
        title = random.choice(titles)
        description = random.choice(descriptions)
        image = random.choice(image_urls)
        display_order = i + 1
        
        # 使用text()执行原生SQL插入，避免ORM模型的限制
        query = text("""
            INSERT INTO story_timeline (date, title, description, image, display_order, created_at, updated_at)
            VALUES (:date, :title, :description, :image, :display_order, NOW(), NOW())
            ON DUPLICATE KEY UPDATE 
                title = VALUES(title), 
                description = VALUES(description), 
                updated_at = NOW()
        """)
        
        try:
            db.execute(query, {
                'date': date,
                'title': title,
                'description': description,
                'image': image,
                'display_order': display_order
            })
            print(f"  已插入/更新故事时间线: {title} ({date})")
        except Exception as e:
            print(f"  插入故事时间线时出错: {e}")
    
    db.commit()
    print("故事时间线数据生成完成！")

def generate_test_sweet_moments(db: Session, count=8):
    """生成甜蜜瞬间测试数据（使用sweet_moments表）"""
    print(f"正在生成{count}条甜蜜瞬间数据（使用sweet_moments表）...")
    
    # 可能的瞬间标题
    titles = [
        '爱的合影', '甜蜜瞬间', '幸福时刻', '美好回忆',
        '快乐的一天', '难忘的旅程', '温馨时光', '浪漫时刻',
        '一起的日子', '永恒的瞬间', '爱情的见证', '我们的故事'
    ]
    
    # 可能的瞬间描述
    descriptions = [
        '记录下我们幸福的时刻，这是我们爱情的见证。',
        '这一天阳光明媚，心情也格外好，和你在一起的时光总是那么美好。',
        '留下我们共同走过的足迹，这些照片将成为我们最珍贵的回忆。',
        '每一张照片都有一个故事，这是属于我们的故事。',
        '那一刻，时间仿佛静止，只有我们两个人的世界。'
    ]
    
    # 模拟图片URL
    image_urls = [
        "moment_1.jpg", "moment_2.jpg", "moment_3.jpg", "moment_4.jpg", "moment_5.jpg",
        "moment_6.jpg", "moment_7.jpg", "moment_8.jpg", "moment_9.jpg", "moment_10.jpg"
    ]
    
    # 使用SQLAlchemy Core直接执行插入
    used_images = set()
    for i in range(count):
        # 确保不重复使用图片URL
        while True:
            image = random.choice(image_urls)
            if image not in used_images:
                used_images.add(image)
                break
        
        date = generate_random_date(2022, 2023)
        title = random.choice(titles)
        description = random.choice(descriptions)
        display_order = i + 1
        
        # 使用text()执行原生SQL插入
        query = text("""
            INSERT INTO sweet_moments (title, description, image, date, display_order, created_at, updated_at)
            VALUES (:title, :description, :image, :date, :display_order, NOW(), NOW())
            ON DUPLICATE KEY UPDATE 
                title = VALUES(title), 
                description = VALUES(description), 
                updated_at = NOW()
        """)
        
        try:
            db.execute(query, {
                'title': title,
                'description': description,
                'image': image,
                'date': date,
                'display_order': display_order
            })
            print(f"  已插入/更新甜蜜瞬间: {title} ({date})")
        except Exception as e:
            print(f"  插入甜蜜瞬间时出错: {e}")
    
    db.commit()
    print("甜蜜瞬间数据生成完成！")

def generate_test_memory_gallery(db: Session, count=15):
    """生成记忆画廊测试数据（使用memory_gallery表）"""
    print(f"正在生成{count}张记忆画廊图片数据（使用memory_gallery表）...")
    
    # 可能的图片分类
    categories = ['旅行', '日常', '节日', '聚会', '风景', '美食', '宠物', '活动']
    
    # 可能的图片标题
    titles = [
        '美丽的风景', '快乐的时光', '美味的晚餐', '可爱的瞬间',
        '难忘的旅行', '温馨的家', '朋友聚会', '节日庆典',
        '城市风光', '自然风光', '艺术展览', '运动时刻'
    ]
    
    # 可能的图片描述
    descriptions = [
        '这是我们在旅行中拍摄的美丽风景。',
        '记录下日常生活中的小确幸。',
        '节日里的欢乐时光，值得永远珍藏。',
        '与朋友们的美好聚会，留下珍贵回忆。',
        '大自然的壮丽景色，令人心旷神怡。'
    ]
    
    # 使用SQLAlchemy Core直接执行插入
    for i in range(count):
        title = random.choice(titles)
        category = random.choice(categories)
        image = f"gallery_{i+1}.jpg"
        description = random.choice(descriptions)
        taken_date = generate_random_date(2022, 2023)
        display_order = i + 1
        
        # 使用text()执行原生SQL插入
        query = text("""
            INSERT INTO memory_gallery (title, category, image, description, taken_date, display_order, created_at, updated_at)
            VALUES (:title, :category, :image, :description, :taken_date, :display_order, NOW(), NOW())
            ON DUPLICATE KEY UPDATE 
                title = VALUES(title), 
                category = VALUES(category), 
                updated_at = NOW()
        """)
        
        try:
            db.execute(query, {
                'title': title,
                'category': category,
                'image': image,
                'description': description,
                'taken_date': taken_date,
                'display_order': display_order
            })
            print(f"  已插入/更新记忆画廊: {title} ({category})")
        except Exception as e:
            print(f"  插入记忆画廊时出错: {e}")
    
    db.commit()
    print("记忆画廊数据生成完成！")

def generate_test_important_dates(db: Session, count=5):
    """生成重要日期倒计时测试数据（使用important_dates表）"""
    print(f"正在生成{count}个重要日期倒计时数据（使用important_dates表）...")
    
    # 可能的倒计时标题（表中使用name列）
    names = [
        '我们的周年纪念日', '情人节', '生日', '约定的旅行',
        '重要的日子', '特殊的时刻', '期待已久的相聚', '新的开始',
        '梦想实现的时刻', '共同的目标'
    ]
    
    # 可能的倒计时描述
    descriptions = [
        '这是我们期待已久的重要日子，让我们一起倒计时吧！',
        '每过一天，我们就离这个特殊时刻更近一步。',
        '期待这一天的到来，相信会是一个难忘的回忆。',
        '时间一天天流逝，我们的约定也越来越近了。',
        '为了这一天，我们已经准备了很久。'
    ]
    
    # 使用SQLAlchemy Core直接执行插入 - 使用正确的列名：name, date, description
    for i in range(count):
        target_date = generate_future_date(10, 365)
        name = random.choice(names)
        description = random.choice(descriptions)
        
        # 根据表实际结构修正SQL插入语句
        query = text("""
            INSERT INTO important_dates (name, date, description)
            VALUES (:name, :date, :description)
            ON DUPLICATE KEY UPDATE 
                name = VALUES(name), 
                date = VALUES(date),
                description = VALUES(description)
        """)
        
        try:
            db.execute(query, {
                'name': name,
                'date': target_date,
                'description': description
            })
            print(f"  已插入/更新重要日期: {name} ({target_date})")
        except Exception as e:
            print(f"  插入重要日期时出错: {e}")
    
    db.commit()
    print("重要日期倒计时数据生成完成！")

def count_table_records(db: Session):
    """统计各表中的记录数"""
    print("\n数据库统计信息：")
    
    tables = [
        ('story_timeline', '故事时间线'),
        ('sweet_moments', '甜蜜瞬间'),
        ('memory_gallery', '记忆画廊'),
        ('important_dates', '重要日期倒计时')
    ]
    
    total = 0
    for table_name, table_desc in tables:
        try:
            count_query = text(f"SELECT COUNT(*) FROM {table_name}")
            result = db.execute(count_query)
            count = result.scalar()
            total += count
            print(f"- {table_desc}: {count} 条")
        except Exception as e:
            print(f"- {table_desc}: 无法统计 ({e})")
    
    print(f"- 总计: {total} 条数据")

def main():
    """主函数"""
    print("开始生成测试数据（使用已存在的表结构）...")
    
    # 创建数据库会话
    db = SessionLocal()
    
    try:
        # 生成各类测试数据
        generate_test_story_timeline(db, 15)
        generate_test_sweet_moments(db, 10)
        generate_test_memory_gallery(db, 20)
        generate_test_important_dates(db, 6)
        
        print("\n所有测试数据生成完成！")
        
        # 统计生成的数据
        count_table_records(db)
        
    except Exception as e:
        print(f"生成测试数据时出错: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    main()