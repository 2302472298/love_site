# 后端API接口规范

## 1. 概述

本文档详细规定了网站互动功能（留言板、点赞、分享）的后端API接口设计，包括接口路径、HTTP方法、请求参数、响应格式、错误处理等。

## 2. 基础信息

- **API基础路径**: `/api`
- **响应格式**: JSON
- **请求方式**: RESTful API规范
- **认证方式**: 本阶段暂不需要用户登录，使用会话标识和IP限制

## 3. 接口详情

### 3.1 留言板接口

#### 3.1.1 获取留言列表

- **路径**: `/api/messages`
- **方法**: `GET`
- **功能**: 获取留言列表，支持分页
- **请求参数**:
  | 参数名 | 类型 | 必填 | 默认值 | 说明 |
  | :--- | :--- | :--- | :--- | :--- |
  | `page` | Integer | 否 | 1 | 页码 |
  | `limit` | Integer | 否 | 10 | 每页数量，最大50 |

- **成功响应**:
  ```json
  {
    "code": 200,
    "data": {
      "messages": [
        {
          "id": 1,
          "nickname": "张三",
          "content": "祝福你们永远幸福！",
          "created_at": "2023-05-20T14:30:00Z",
          "likes_count": 5,
          "is_liked": false
        },
        {
          "id": 2,
          "nickname": "李四",
          "content": "很喜欢你们的故事！",
          "created_at": "2023-05-21T10:15:00Z",
          "likes_count": 3,
          "is_liked": true
        }
      ],
      "total": 100,
      "page": 1,
      "pages": 10
    },
    "message": "success"
  }
  ```

- **错误响应**:
  ```json
  {
    "code": 400,
    "message": "参数错误",
    "data": null
  }
  ```

#### 3.1.2 添加新留言

- **路径**: `/api/messages`
- **方法**: `POST`
- **功能**: 提交新留言
- **请求体**:
  ```json
  {
    "nickname": "王五",
    "email": "wangwu@example.com",
    "content": "非常感人的爱情故事！"
  }
  ```

- **请求参数验证**:
  | 字段名 | 类型 | 验证规则 | 说明 |
  | :--- | :--- | :--- | :--- |
  | `nickname` | String | 必填，长度2-50 | 留言者昵称 |
  | `email` | String | 必填，有效的邮箱格式 | 留言者邮箱 |
  | `content` | String | 必填，长度5-500 | 留言内容 |

- **成功响应**:
  ```json
  {
    "code": 201,
    "data": {
      "id": 3,
      "nickname": "王五",
      "content": "非常感人的爱情故事！",
      "created_at": "2023-05-22T09:20:00Z",
      "likes_count": 0
    },
    "message": "留言成功"
  }
  ```

- **错误响应**:
  ```json
  {
    "code": 400,
    "message": "验证失败：昵称长度应在2-50个字符之间",
    "data": null
  }
  ```

  ```json
  {
    "code": 429,
    "message": "留言过于频繁，请稍后再试",
    "data": null
  }
  ```

#### 3.1.3 获取单条留言详情

- **路径**: `/api/messages/{id}`
- **方法**: `GET`
- **功能**: 获取指定留言的详细信息
- **路径参数**:
  | 参数名 | 类型 | 必填 | 说明 |
  | :--- | :--- | :--- | :--- |
  | `id` | Integer | 是 | 留言ID |

- **成功响应**:
  ```json
  {
    "code": 200,
    "data": {
      "id": 1,
      "nickname": "张三",
      "content": "祝福你们永远幸福！",
      "created_at": "2023-05-20T14:30:00Z",
      "likes_count": 5,
      "is_liked": false
    },
    "message": "success"
  }
  ```

- **错误响应**:
  ```json
  {
    "code": 404,
    "message": "留言不存在",
    "data": null
  }
  ```

### 3.2 点赞接口

#### 3.2.1 点赞/取消点赞

- **路径**: `/api/likes`
- **方法**: `POST`
- **功能**: 对指定内容进行点赞或取消点赞
- **请求体**:
  ```json
  {
    "content_type": "message",
    "content_id": 1
  }
  ```

- **请求参数验证**:
  | 字段名 | 类型 | 验证规则 | 说明 |
  | :--- | :--- | :--- | :--- |
  | `content_type` | String | 必填，值为"story"或"message" | 内容类型 |
  | `content_id` | Integer | 必填，大于0 | 内容ID |

- **成功响应**:
  ```json
  {
    "code": 200,
    "data": {
      "is_liked": true,
      "likes_count": 6,
      "message": "点赞成功"
    }
  }
  ```
  或
  ```json
  {
    "code": 200,
    "data": {
      "is_liked": false,
      "likes_count": 5,
      "message": "取消点赞成功"
    }
  }
  ```

- **错误响应**:
  ```json
  {
    "code": 400,
    "message": "无效的内容类型",
    "data": null
  }
  ```

  ```json
  {
    "code": 404,
    "message": "内容不存在",
    "data": null
  }
  ```

#### 3.2.2 批量获取点赞状态

- **路径**: `/api/likes/batch`
- **方法**: `POST`
- **功能**: 批量获取多个内容的点赞状态
- **请求体**:
  ```json
  {
    "items": [
      {"content_type": "message", "content_id": 1},
      {"content_type": "message", "content_id": 2},
      {"content_type": "story", "content_id": 1}
    ]
  }
  ```

- **成功响应**:
  ```json
  {
    "code": 200,
    "data": {
      "status": {
        "message_1": {"is_liked": true, "likes_count": 5},
        "message_2": {"is_liked": false, "likes_count": 3},
        "story_1": {"is_liked": true, "likes_count": 10}
      }
    },
    "message": "success"
  }
  ```

### 3.3 分享功能接口

#### 3.3.1 获取分享配置

- **路径**: `/api/share/config`
- **方法**: `GET`
- **功能**: 获取网站分享的基础配置信息
- **请求参数**: 无

- **成功响应**:
  ```json
  {
    "code": 200,
    "data": {
      "site_title": "我们的爱情故事",
      "site_description": "记录我们从相识、相知到相爱的美好时光",
      "site_url": "https://example.com",
      "site_image": "https://example.com/assets/share.jpg",
      "wechat_appid": "wx1234567890",
      "supported_platforms": ["wechat", "weibo", "qq", "copy"]
    },
    "message": "success"
  }
  ```

#### 3.3.2 生成分享链接

- **路径**: `/api/share/link`
- **方法**: `GET`
- **功能**: 为指定平台生成分享链接
- **请求参数**:
  | 参数名 | 类型 | 必填 | 说明 |
  | :--- | :--- | :--- | :--- |
  | `platform` | String | 是 | 平台标识：weibo、qq |
  | `title` | String | 否 | 自定义分享标题 |
  | `desc` | String | 否 | 自定义分享描述 |
  | `image` | String | 否 | 自定义分享图片URL |

- **成功响应**:
  ```json
  {
    "code": 200,
    "data": {
      "platform": "weibo",
      "share_url": "https://service.weibo.com/share/share.php?url=https%3A%2F%2Fexample.com&title=我们的爱情故事&pic=https%3A%2F%2Fexample.com%2Fassets%2Fshare.jpg",
      "qrcode_data": null
    },
    "message": "success"
  }
  ```
  微信平台响应:
  ```json
  {
    "code": 200,
    "data": {
      "platform": "wechat",
      "share_url": null,
      "qrcode_data": "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAA..."
    },
    "message": "success"
  }
  ```

## 4. 数据模型

### 4.1 留言模型 (Message)

```python
class Message(Base):
    __tablename__ = "messages"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nickname = Column(String(50), nullable=False)
    email = Column(String(100), nullable=False)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    ip_address = Column(String(50), nullable=True)
    user_agent = Column(String(255), nullable=True)
    is_published = Column(Boolean, default=True)
```

### 4.2 点赞模型 (Like)

```python
class Like(Base):
    __tablename__ = "likes"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    content_type = Column(Enum("story", "message"), nullable=False)
    content_id = Column(Integer, nullable=False)
    session_id = Column(String(100), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    ip_address = Column(String(50), nullable=True)
    user_agent = Column(String(255), nullable=True)
    
    # 确保每个会话对同一内容只能点赞一次
    __table_args__ = (
        UniqueConstraint('content_type', 'content_id', 'session_id', name='unique_like'),
    )
```

### 4.3 点赞计数模型 (LikeCount)

```python
class LikeCount(Base):
    __tablename__ = "likes_count"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    content_type = Column(Enum("story", "message"), nullable=False)
    content_id = Column(Integer, nullable=False)
    count = Column(Integer, default=0)
    
    # 确保每个内容只有一条计数记录
    __table_args__ = (
        UniqueConstraint('content_type', 'content_id', name='unique_content'),
    )
```

## 5. 请求验证模型 (Pydantic)

### 5.1 留言相关

```python
class MessageCreate(BaseModel):
    nickname: str = Field(..., min_length=2, max_length=50, description="留言者昵称")
    email: str = Field(..., regex=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$", description="留言者邮箱")
    content: str = Field(..., min_length=5, max_length=500, description="留言内容")

class MessageResponse(BaseModel):
    id: int
    nickname: str
    content: str
    created_at: datetime
    likes_count: int = 0
    is_liked: bool = False
    
    class Config:
        orm_mode = True

class MessageListResponse(BaseModel):
    messages: List[MessageResponse]
    total: int
    page: int
    pages: int
```

### 5.2 点赞相关

```python
class LikeRequest(BaseModel):
    content_type: Literal["story", "message"] = Field(..., description="内容类型")
    content_id: int = Field(..., gt=0, description="内容ID")

class LikeStatus(BaseModel):
    is_liked: bool
    likes_count: int
    message: str = ""

class LikeBatchItem(BaseModel):
    content_type: Literal["story", "message"]
    content_id: int

class LikeBatchRequest(BaseModel):
    items: List[LikeBatchItem]
```

## 6. 错误处理

### 6.1 通用错误码

| 错误码 | 描述 | HTTP状态码 |
| :--- | :--- | :--- |
| 200 | 请求成功 | 200 OK |
| 201 | 创建成功 | 201 Created |
| 400 | 请求参数错误 | 400 Bad Request |
| 404 | 资源不存在 | 404 Not Found |
| 409 | 资源冲突 | 409 Conflict |
| 429 | 请求过于频繁 | 429 Too Many Requests |
| 500 | 服务器内部错误 | 500 Internal Server Error |

### 6.2 错误响应格式

```json
{
  "code": 错误码,
  "message": "错误描述信息",
  "data": null
}
```

## 7. 中间件

### 7.1 CORS中间件配置

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应该设置具体的域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### 7.2 防刷中间件

- 基于IP的请求频率限制
- 基于会话标识的请求频率限制
- 限制留言和点赞操作的频率

## 8. 性能优化

- 为常用查询添加索引
- 使用连接池优化数据库连接
- 实现缓存机制减少数据库查询
- 优化分页查询性能

## 9. 安全考虑

- 输入验证和XSS防护
- SQL注入防护
- CSRF防护
- 请求限流防滥用
- 敏感信息保护（如邮箱只存储不显示）

## 10. 部署建议

- 使用Gunicorn/uWSGI作为应用服务器
- Nginx作为反向代理和静态文件服务
- 启用HTTPS
- 配置适当的超时和缓存策略