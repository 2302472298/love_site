from app.database import SessionLocal
from app.models import story, moment, gallery, countdown, message, likes
import datetime

# 创建数据库会话
db = SessionLocal()

try:
    # 生成故事时间线数据
    print("开始生成故事时间线数据...")
    story_data = [
        story.StoryTimeline(
            date="2024-01-15",
            title="初次相遇",
            description="在那个阳光明媚的午后，我们第一次见面，仿佛命运的安排。",
            icon="heart",
            side="left"
        ),
        story.StoryTimeline(
            date="2024-02-14",
            title="情人节告白",
            description="在浪漫的情人节，我们确定了关系，开始了这段美好的旅程。",
            icon="gift",
            side="right"
        ),
        story.StoryTimeline(
            date="2024-03-20",
            title="第一次旅行",
            description="一起去了海边，看日出日落，留下了美好的回忆。",
            icon="umbrella-beach",
            side="left"
        )
    ]
    db.add_all(story_data)
    
    # 生成甜蜜瞬间数据
    print("开始生成甜蜜瞬间数据...")
    moment_data = [
        moment.Moment(
            image_url="https://picsum.photos/800/600?random=1",
            title="海边漫步",
            description="夕阳西下，我们手牵手走在沙滩上。",
            date="2024-03-20",
            aspect_ratio=4/3
        ),
        moment.Moment(
            image_url="https://picsum.photos/800/600?random=2",
            title="咖啡馆小憩",
            description="周末下午，一起在咖啡馆看书聊天。",
            date="2024-04-10",
            aspect_ratio=16/9
        )
    ]
    db.add_all(moment_data)
    
    # 生成记忆画廊数据
    print("开始生成记忆画廊数据...")
    gallery_data = [
        gallery.GalleryImage(
            image_url="https://picsum.photos/600/600?random=3",
            title="生日派对",
            category="派对"
        ),
        gallery.GalleryImage(
            image_url="https://picsum.photos/600/600?random=4",
            title="公园野餐",
            category="户外"
        ),
        gallery.GalleryImage(
            image_url="https://picsum.photos/600/600?random=5",
            title="电影之夜",
            category="日常"
        )
    ]
    db.add_all(gallery_data)
    
    # 生成倒计时数据
    print("开始生成倒计时数据...")
    countdown_data = [
        countdown.Countdown(
            target_date="2024-12-25T12:00:00",
            title="圣诞节",
            description="一起过的第一个圣诞节"
        ),
        countdown.Countdown(
            target_date="2025-01-15T00:00:00",
            title="周年纪念",
            description="相遇一周年纪念日"
        )
    ]
    db.add_all(countdown_data)
    
    # 生成留言板数据
    print("开始生成留言板数据...")
    message_data = [
        message.Message(
            nickname="小明",
            email="xiaoming@example.com",
            content="祝福你们永远幸福快乐！",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            is_published=True
        ),
        message.Message(
            nickname="小红",
            email="xiaohong@example.com",
            content="看到你们的故事很感动，希望你们能一直走下去！",
            ip_address="192.168.1.2",
            user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
            is_published=True
        ),
        message.Message(
            nickname="小李",
            email="xiaoli@example.com",
            content="祝福这对甜蜜的恋人！",
            ip_address="192.168.1.3",
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X)",
            is_published=True
        )
    ]
    db.add_all(message_data)
    
    # 提交一次以获取ID
    db.commit()
    
    # 生成点赞记录数据
    print("开始生成点赞数据...")
    like_data = [
        # 为故事时间线点赞
        likes.Like(
            content_type="story",
            content_id=1,
            session_id="session_1",
            ip_address="192.168.1.10",
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        ),
        likes.Like(
            content_type="story",
            content_id=2,
            session_id="session_2",
            ip_address="192.168.1.11",
            user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"
        ),
        # 为留言点赞
        likes.Like(
            content_type="message",
            content_id=1,
            session_id="session_3",
            ip_address="192.168.1.12",
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X)"
        ),
        likes.Like(
            content_type="message",
            content_id=2,
            session_id="session_4",
            ip_address="192.168.1.13",
            user_agent="Mozilla/5.0 (Android 13; Mobile; rv:109.0)"
        )
    ]
    db.add_all(like_data)
    
    # 生成点赞计数数据
    print("开始生成点赞计数数据...")
    like_count_data = [
        likes.LikeCount(
            content_type="story",
            content_id=1,
            count=1
        ),
        likes.LikeCount(
            content_type="story",
            content_id=2,
            count=1
        ),
        likes.LikeCount(
            content_type="message",
            content_id=1,
            count=1
        ),
        likes.LikeCount(
            content_type="message",
            content_id=2,
            count=1
        )
    ]
    db.add_all(like_count_data)
    
    # 提交事务
    db.commit()
    print("测试数据生成完成！")
    
except Exception as e:
    print(f"生成测试数据时出错: {e}")
    db.rollback()
finally:
    db.close()
