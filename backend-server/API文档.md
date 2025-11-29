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

## 快速开始

### API基础URL

所有API端点都以以下基础URL开头：
```
http://localhost:8000/api
```

### API文档访问

启动服务后，可以通过以下地址访问自动生成的交互式API文档：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 1. 故事时间线 API

### 1.1 获取所有故事时间线

- **URL**: `/api/stories`
- **方法**: `GET`
- **描述**: 获取系统中所有的故事时间线，按日期降序排列
- **响应**: 
  ```json
  [
    {
      "date": "2024.02.14",
      "title": "情人节",
      "description": "我们一起度过的第一个情人节",
      "icon": "fas fa-heart",
      "side": "left",
      "id": 1,
      "created_at": "2024-02-15T10:00:00",
      "updated_at": null
    }
  ]
  ```

### 1.2 获取单个故事时间线

- **URL**: `/api/stories/{story_id}`
- **方法**: `GET`
- **描述**: 根据ID获取特定的故事时间线详情
- **路径参数**:
  - `story_id`: 故事时间线的唯一标识符
- **成功响应**: 
  ```json
  {
    "date": "2024.02.14",
    "title": "情人节",
    "description": "我们一起度过的第一个情人节",
    "icon": "fas fa-heart",
    "side": "left",
    "id": 1,
    "created_at": "2024-02-15T10:00:00",
    "updated_at": null
  }
  ```
- **错误响应**: 
  ```json
  {
    "detail": "时间线项目未找到"
  }
  ```

### 1.3 创建故事时间线

- **URL**: `/api/stories`
- **方法**: `POST`
- **描述**: 创建新的故事时间线项目
- **请求体**: 
  ```json
  {
    "date": "2024.02.14",
    "title": "情人节",
    "description": "我们一起度过的第一个情人节",
    "icon": "fas fa-heart",
    "side": "left"
  }
  ```
- **响应**: 
  ```json
  {
    "date": "2024.02.14",
    "title": "情人节",
    "description": "我们一起度过的第一个情人节",
    "icon": "fas fa-heart",
    "side": "left",
    "id": 1,
    "created_at": "2024-02-15T10:00:00",
    "updated_at": null
  }
  ```

### 1.4 更新故事时间线

- **URL**: `/api/stories/{story_id}`
- **方法**: `PUT`
- **描述**: 更新指定ID的故事时间线信息
- **路径参数**:
  - `story_id`: 故事时间线的唯一标识符
- **请求体**: 
  ```json
  {
    "title": "更新后的标题",
    "description": "更新后的描述"
  }
  ```
- **响应**: 
  ```json
  {
    "date": "2024.02.14",
    "title": "更新后的标题",
    "description": "更新后的描述",
    "icon": "fas fa-heart",
    "side": "left",
    "id": 1,
    "created_at": "2024-02-15T10:00:00",
    "updated_at": "2024-02-16T15:30:00"
  }
  ```
- **错误响应**: 
  ```json
  {
    "detail": "时间线项目未找到"
  }
  ```

### 1.5 删除故事时间线

- **URL**: `/api/stories/{story_id}`
- **方法**: `DELETE`
- **描述**: 删除指定ID的故事时间线项目
- **路径参数**:
  - `story_id`: 故事时间线的唯一标识符
- **响应**: 
  ```json
  {
    "message": "时间线项目已成功删除"
  }
  ```
- **错误响应**: 
  ```json
  {
    "detail": "时间线项目未找到"
  }
  ```

## 2. 甜蜜瞬间 API

### 2.1 获取所有甜蜜瞬间

- **URL**: `/api/moments`
- **方法**: `GET`
- **描述**: 获取系统中所有的甜蜜瞬间，按ID降序排列
- **响应**: 
  ```json
  [
    {
      "image_url": "https://picsum.photos/800/600",
      "title": "海边漫步",
      "description": "夕阳西下，我们手牵手走在沙滩上",
      "date": "2024-03-20",
      "aspect_ratio": 1.33333,
      "id": 1,
      "created_at": "2024-03-21T09:00:00",
      "updated_at": null
    }
  ]
  ```

### 2.2 获取单个甜蜜瞬间

- **URL**: `/api/moments/{moment_id}`
- **方法**: `GET`
- **描述**: 根据ID获取特定的甜蜜瞬间详情
- **路径参数**:
  - `moment_id`: 甜蜜瞬间的唯一标识符
- **成功响应**: 
  ```json
  {
    "image_url": "https://picsum.photos/800/600",
    "title": "海边漫步",
    "description": "夕阳西下，我们手牵手走在沙滩上",
    "date": "2024-03-20",
    "aspect_ratio": 1.33333,
    "id": 1,
    "created_at": "2024-03-21T09:00:00",
    "updated_at": null
  }
  ```
- **错误响应**: 
  ```json
  {
    "detail": "甜蜜瞬间未找到"
  }
  ```

### 2.3 创建甜蜜瞬间

- **URL**: `/api/moments`
- **方法**: `POST`
- **描述**: 创建新的甜蜜瞬间
- **请求体**: 
  ```json
  {
    "image_url": "https://picsum.photos/800/600",
    "title": "海边漫步",
    "description": "夕阳西下，我们手牵手走在沙滩上",
    "date": "2024-03-20",
    "aspect_ratio": 1.33333
  }
  ```
- **响应**: 
  ```json
  {
    "image_url": "https://picsum.photos/800/600",
    "title": "海边漫步",
    "description": "夕阳西下，我们手牵手走在沙滩上",
    "date": "2024-03-20",
    "aspect_ratio": 1.33333,
    "id": 1,
    "created_at": "2024-03-21T09:00:00",
    "updated_at": null
  }
  ```

### 2.4 更新甜蜜瞬间

- **URL**: `/api/moments/{moment_id}`
- **方法**: `PUT`
- **描述**: 更新指定ID的甜蜜瞬间信息
- **路径参数**:
  - `moment_id`: 甜蜜瞬间的唯一标识符
- **请求体**: 
  ```json
  {
    "title": "更新后的标题",
    "description": "更新后的描述"
  }
  ```
- **响应**: 
  ```json
  {
    "image_url": "https://picsum.photos/800/600",
    "title": "更新后的标题",
    "description": "更新后的描述",
    "date": "2024-03-20",
    "aspect_ratio": 1.33333,
    "id": 1,
    "created_at": "2024-03-21T09:00:00",
    "updated_at": "2024-03-22T14:00:00"
  }
  ```
- **错误响应**: 
  ```json
  {
    "detail": "甜蜜瞬间未找到"
  }
  ```

### 2.5 删除甜蜜瞬间

- **URL**: `/api/moments/{moment_id}`
- **方法**: `DELETE`
- **描述**: 删除指定ID的甜蜜瞬间
- **路径参数**:
  - `moment_id`: 甜蜜瞬间的唯一标识符
- **响应**: 
  ```json
  {
    "message": "甜蜜瞬间已成功删除"
  }
  ```
- **错误响应**: 
  ```json
  {
    "detail": "甜蜜瞬间未找到"
  }
  ```

## 3. 记忆画廊 API

### 3.1 获取画廊图片列表

- **URL**: `/api/gallery`
- **方法**: `GET`
- **描述**: 返回所有记忆画廊图片，支持按分类进行筛选
- **查询参数**:
  - `category`: 可选，图片分类，用于筛选特定分类的图片
- **响应**: 
  ```json
  [
    {
      "image_url": "https://picsum.photos/600/600",
      "title": "生日派对",
      "category": "派对",
      "id": 1,
      "created_at": "2024-01-01T18:00:00",
      "updated_at": null
    }
  ]
  ```

### 3.2 获取图片分类列表

- **URL**: `/api/gallery/categories`
- **方法**: `GET`
- **描述**: 返回所有已存在的图片分类名称
- **响应**: 
  ```json
  ["派对", "旅行", "日常", "约会"]
  ```

### 3.3 获取单个图片详情

- **URL**: `/api/gallery/{image_id}`
- **方法**: `GET`
- **描述**: 根据ID获取特定的画廊图片详细信息
- **路径参数**:
  - `image_id`: 图片的唯一标识符
- **成功响应**: 
  ```json
  {
    "image_url": "https://picsum.photos/600/600",
    "title": "生日派对",
    "category": "派对",
    "id": 1,
    "created_at": "2024-01-01T18:00:00",
    "updated_at": null
  }
  ```
- **错误响应**: 
  ```json
  {
    "detail": "图片未找到"
  }
  ```

### 3.4 创建新图片

- **URL**: `/api/gallery`
- **方法**: `POST`
- **描述**: 添加新的记忆画廊图片
- **请求体**: 
  ```json
  {
    "image_url": "https://picsum.photos/600/600",
    "title": "生日派对",
    "category": "派对"
  }
  ```
- **响应**: 
  ```json
  {
    "image_url": "https://picsum.photos/600/600",
    "title": "生日派对",
    "category": "派对",
    "id": 1,
    "created_at": "2024-01-01T18:00:00",
    "updated_at": null
  }
  ```

### 3.5 更新图片信息

- **URL**: `/api/gallery/{image_id}`
- **方法**: `PUT`
- **描述**: 更新指定ID的画廊图片信息
- **路径参数**:
  - `image_id`: 图片的唯一标识符
- **请求体**: 
  ```json
  {
    "title": "更新后的标题",
    "category": "新分类"
  }
  ```
- **响应**: 
  ```json
  {
    "image_url": "https://picsum.photos/600/600",
    "title": "更新后的标题",
    "category": "新分类",
    "id": 1,
    "created_at": "2024-01-01T18:00:00",
    "updated_at": "2024-01-02T10:30:00"
  }
  ```
- **错误响应**: 
  ```json
  {
    "detail": "图片未找到"
  }
  ```

### 3.6 删除图片

- **URL**: `/api/gallery/{image_id}`
- **方法**: `DELETE`
- **描述**: 删除指定ID的画廊图片
- **路径参数**:
  - `image_id`: 图片的唯一标识符
- **响应**: 
  ```json
  {
    "message": "图片已成功删除"
  }
  ```
- **错误响应**: 
  ```json
  {
    "detail": "图片未找到"
  }
  ```

## 4. 倒计时 API

### 4.1 获取倒计时列表

- **URL**: `/api/countdowns`
- **方法**: `GET`
- **描述**: 返回所有重要日期倒计时项目
- **响应**: 
  ```json
  [
    {
      "target_date": "2024-12-25T12:00:00",
      "title": "圣诞节",
      "description": "一起过的第一个圣诞节",
      "id": 1,
      "created_at": "2024-11-01T09:00:00",
      "updated_at": null
    }
  ]
  ```

### 4.2 获取单个倒计时详情

- **URL**: `/api/countdowns/{countdown_id}`
- **方法**: `GET`
- **描述**: 根据ID获取特定的倒计时项目详细信息
- **路径参数**:
  - `countdown_id`: 倒计时项目的唯一标识符
- **成功响应**: 
  ```json
  {
    "target_date": "2024-12-25T12:00:00",
    "title": "圣诞节",
    "description": "一起过的第一个圣诞节",
    "id": 1,
    "created_at": "2024-11-01T09:00:00",
    "updated_at": null
  }
  ```
- **错误响应**: 
  ```json
  {
    "detail": "倒计时项目未找到"
  }
  ```

### 4.3 创建新倒计时

- **URL**: `/api/countdowns`
- **方法**: `POST`
- **描述**: 添加新的重要日期倒计时项目
- **请求体**: 
  ```json
  {
    "target_date": "2024-12-25T12:00:00",
    "title": "圣诞节",
    "description": "一起过的第一个圣诞节"
  }
  ```
- **响应**: 
  ```json
  {
    "target_date": "2024-12-25T12:00:00",
    "title": "圣诞节",
    "description": "一起过的第一个圣诞节",
    "id": 1,
    "created_at": "2024-11-01T09:00:00",
    "updated_at": null
  }
  ```

### 4.4 更新倒计时信息

- **URL**: `/api/countdowns/{countdown_id}`
- **方法**: `PUT`
- **描述**: 更新指定ID的倒计时项目信息
- **路径参数**:
  - `countdown_id`: 倒计时项目的唯一标识符
- **请求体**: 
  ```json
  {
    "title": "更新后的标题",
    "description": "更新后的描述"
  }
  ```
- **响应**: 
  ```json
  {
    "target_date": "2024-12-25T12:00:00",
    "title": "更新后的标题",
    "description": "更新后的描述",
    "id": 1,
    "created_at": "2024-11-01T09:00:00",
    "updated_at": "2024-11-02T15:00:00"
  }
  ```
- **错误响应**: 
  ```json
  {
    "detail": "倒计时项目未找到"
  }
  ```

### 4.5 删除倒计时

- **URL**: `/api/countdowns/{countdown_id}`
- **方法**: `DELETE`
- **描述**: 删除指定ID的倒计时项目
- **路径参数**:
  - `countdown_id`: 倒计时项目的唯一标识符
- **响应**: 
  ```json
  {
    "message": "倒计时项目已成功删除"
  }
  ```
- **错误响应**: 
  ```json
  {
    "detail": "倒计时项目未找到"
  }
  ```

## 5. 数据结构说明

### 5.1 故事时间线数据结构

**StoryTimeline**
- `id`: 整数，主键，自增
- `date`: 字符串，日期，格式如：2021.02.14
- `title`: 字符串，标题，最大长度200
- `description`: 文本，描述
- `icon`: 字符串，图标类名，如：fas fa-heart，最大长度100
- `side`: 字符串，位置，只能是'left'或'right'
- `created_at`: 日期时间，创建时间
- `updated_at`: 日期时间，更新时间

### 5.2 甜蜜瞬间数据结构

**Moment**
- `id`: 整数，主键，自增
- `image_url`: 字符串，图片URL，最大长度500
- `title`: 字符串，标题，最大长度200
- `description`: 文本，描述
- `date`: 字符串，日期，格式如：2022.08.15
- `aspect_ratio`: 浮点数，图片宽高比，默认0.75（4:3）
- `created_at`: 日期时间，创建时间
- `updated_at`: 日期时间，更新时间

### 5.3 记忆画廊数据结构

**GalleryImage**
- `id`: 整数，主键，自增
- `image_url`: 字符串，图片URL，最大长度500
- `title`: 字符串，标题，最大长度200
- `category`: 字符串，分类，最大长度100
- `created_at`: 日期时间，创建时间
- `updated_at`: 日期时间，更新时间

### 5.4 倒计时数据结构

**Countdown**
- `id`: 整数，主键，自增
- `target_date`: 字符串，目标日期时间，格式如：2024-12-25T12:00:00
- `title`: 字符串，标题，最大长度200
- `description`: 文本，描述
- `created_at`: 日期时间，创建时间
- `updated_at`: 日期时间，更新时间

## 6. 错误处理

### 6.1 标准HTTP状态码

- **200 OK**: 请求成功
- **201 Created**: 资源创建成功
- **400 Bad Request**: 请求参数错误
- **404 Not Found**: 资源不存在
- **500 Internal Server Error**: 服务器内部错误

### 6.2 错误响应格式

错误响应统一使用以下格式：
```json
{
  "detail": "错误描述信息"
}
```

## 7. 开发和调试

FastAPI自动生成的交互式API文档可通过以下地址访问：
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

这些文档提供了API的可视化界面，支持直接测试API端点。

## 8. 前端集成建议

### 8.1 API调用示例（JavaScript）

```javascript
// 示例：获取所有故事时间线
async function getStories() {
  try {
    const response = await fetch('http://localhost:8000/api/stories');
    if (!response.ok) {
      throw new Error(`HTTP error! Status: ${response.status}`);
    }
    const data = await response.json();
    return data;
  } catch (error) {
    console.error('获取故事时间线失败:', error);
    throw error;
  }
}

// 示例：创建新的故事时间线
async function createStory(storyData) {
  try {
    const response = await fetch('http://localhost:8000/api/stories', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(storyData)
    });
    if (!response.ok) {
      throw new Error(`HTTP error! Status: ${response.status}`);
    }
    const data = await response.json();
    return data;
  } catch (error) {
    console.error('创建故事时间线失败:', error);
    throw error;
  }
}
```

### 8.2 数据转换建议

前端可能需要在驼峰命名和下划线命名之间进行转换：

```javascript
// 下划线转驼峰
function snakeToCamel(obj) {
  if (Array.isArray(obj)) {
    return obj.map(item => snakeToCamel(item));
  } else if (obj && typeof obj === 'object') {
    const newObj = {};
    for (const key in obj) {
      if (obj.hasOwnProperty(key)) {
        const newKey = key.replace(/_([a-z])/g, (match, letter) => letter.toUpperCase());
        newObj[newKey] = snakeToCamel(obj[key]);
      }
    }
    return newObj;
  }
  return obj;
}

// 驼峰转下划线
function camelToSnake(obj) {
  if (Array.isArray(obj)) {
    return obj.map(item => camelToSnake(item));
  } else if (obj && typeof obj === 'object') {
    const newObj = {};
    for (const key in obj) {
      if (obj.hasOwnProperty(key)) {
        const newKey = key.replace(/([A-Z])/g, '_$1').toLowerCase();
        newObj[newKey] = camelToSnake(obj[key]);
      }
    }
    return newObj;
  }
  return obj;
}
```