# 恋爱纪念网站 API 文档

## 项目概述

这是一个基于 FastAPI 构建的恋爱纪念网站后端服务，提供以下核心功能：
- 故事时间线：记录恋爱中的重要事件和里程碑
- 甜蜜瞬间：保存和展示恋爱中的美好瞬间（带图片）
- 记忆画廊：分类展示恋爱中的照片
- 重要日期倒计时：记录和倒计时重要的纪念日

## 技术栈

- 后端框架：FastAPI
- 数据库：SQLite（开发）/ MySQL（生产）
- ORM：SQLAlchemy
- 数据验证：Pydantic V2
- 文档：Swagger UI（自动生成）
- 测试：pytest

## 快速开始

### 安装依赖

```bash
cd backend-server
pip install -r requirements.txt
```

### 环境配置

在启动服务前，请确保已配置必要的环境变量或修改 `app/config.py` 文件中的配置项：

```python
# 数据库配置
DATABASE_URL = "mysql+pymysql://username:password@localhost:3306/love_site"

# CORS配置
CORS_ORIGINS = ["*"]
```

### 数据库初始化

```bash
# 运行数据库迁移
alembic upgrade head
```

### 启动服务

```bash
# 开发模式
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 生产模式
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### API文档访问

启动服务后，可以通过以下地址访问自动生成的API文档：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API 端点

### 故事时间线 (Timelines)

#### 获取所有时间线
```
GET /api/timelines
```

#### 获取单个时间线
```
GET /api/timelines/{id}
```

#### 创建时间线
```
POST /api/timelines
Content-Type: application/json

{
  "title": "标题",
  "description": "描述",
  "date": "2024-01-01"
}
```

#### 更新时间线
```
PUT /api/timelines/{id}
Content-Type: application/json

{
  "title": "新标题",
  "description": "新描述",
  "date": "2024-01-02"
}
```

#### 删除时间线
```
DELETE /api/timelines/{id}
```

### 甜蜜瞬间 (Moments)

#### 获取所有甜蜜瞬间
```
GET /api/moments
```

#### 获取单个甜蜜瞬间
```
GET /api/moments/{id}
```

#### 创建甜蜜瞬间
```
POST /api/moments
Content-Type: application/json

{
  "title": "瞬间标题",
  "description": "瞬间描述",
  "image_url": "https://example.com/image.jpg",
  "date": "2024-01-01",
  "aspect_ratio": "16:9"
}
```

#### 更新甜蜜瞬间
```
PUT /api/moments/{id}
Content-Type: application/json

{
  "title": "新标题",
  "image_url": "https://example.com/new_image.jpg"
}
```

#### 删除甜蜜瞬间
```
DELETE /api/moments/{id}
```

### 记忆画廊 (Gallery)

#### 获取所有画廊图片
```
GET /api/gallery
```

#### 按分类获取画廊图片
```
GET /api/gallery?category=日常生活
```

#### 获取单个画廊图片
```
GET /api/gallery/{id}
```

#### 获取所有分类
```
GET /api/gallery/categories
```

#### 创建画廊图片
```
POST /api/gallery
Content-Type: application/json

{
  "title": "图片标题",
  "image_url": "https://example.com/image.jpg",
  "category": "日常生活"
}
```

#### 更新画廊图片
```
PUT /api/gallery/{id}
Content-Type: application/json

{
  "title": "新标题",
  "category": "旅行记忆"
}
```

#### 删除画廊图片
```
DELETE /api/gallery/{id}
```

### 重要日期倒计时 (Countdowns)

#### 获取所有倒计时
```
GET /api/countdowns
```

#### 获取单个倒计时
```
GET /api/countdowns/{id}
```

#### 创建倒计时
```
POST /api/countdowns
Content-Type: application/json

{
  "title": "倒计时标题",
  "description": "倒计时描述",
  "date": "2024-12-31"
}
```

#### 更新倒计时
```
PUT /api/countdowns/{id}
Content-Type: application/json

{
  "title": "新标题",
  "date": "2025-01-01"
}
```

#### 删除倒计时
```
DELETE /api/countdowns/{id}
```

### 系统状态

#### 健康检查
```
GET /health
```

#### 应用信息
```
GET /info
```

## 数据模型

### 故事时间线 (StoryTimeline)
- `id`: 时间线ID (int)
- `title`: 标题 (str)
- `description`: 描述 (str)
- `date`: 日期 (date)
- `created_at`: 创建时间 (datetime)
- `updated_at`: 更新时间 (datetime)

### 甜蜜瞬间 (Moment)
- `id`: 瞬间ID (int)
- `title`: 标题 (str)
- `description`: 描述 (str)
- `image_url`: 图片URL (str)
- `date`: 日期 (date)
- `aspect_ratio`: 图片宽高比 (str)
- `created_at`: 创建时间 (datetime)
- `updated_at`: 更新时间 (datetime)

### 记忆画廊 (GalleryImage)
- `id`: 图片ID (int)
- `title`: 标题 (str)
- `image_url`: 图片URL (str)
- `category`: 分类 (str)
- `created_at`: 创建时间 (datetime)
- `updated_at`: 更新时间 (datetime)

### 重要日期倒计时 (Countdown)
- `id`: 倒计时ID (int)
- `title`: 标题 (str)
- `description`: 描述 (str)
- `date`: 目标日期 (date)
- `created_at`: 创建时间 (datetime)
- `updated_at`: 更新时间 (datetime)

## 错误处理

API 使用标准的 HTTP 状态码和一致的错误响应格式：

```json
{
  "detail": "错误描述",
  "error_code": "ERROR_CODE"
}
```

常见的错误状态码：
- `400`: 请求参数错误
- `404`: 资源不存在
- `422`: 请求数据格式错误
- `500`: 服务器内部错误

## 测试

运行测试套件：

```bash
cd backend-server
pytest tests/
```

## 部署

### Docker 部署

创建 Dockerfile：

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

构建并运行容器：

```bash
docker build -t love-site-backend .
docker run -p 8000:8000 love-site-backend
```

### 环境变量

以下环境变量可用于配置服务：

- `DATABASE_URL`: 数据库连接 URL
- `CORS_ORIGINS`: 允许的 CORS 源列表
- `DEBUG`: 是否启用调试模式 (True/False)

## 贡献指南

欢迎提交 Issue 和 Pull Request 来改进这个项目！

## 许可证

MIT
