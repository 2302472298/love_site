import pytest


def test_get_gallery_images(client, test_db):
    """测试获取所有画廊图片"""
    # 创建测试数据
    from tests.conftest import create_test_gallery_image
    create_test_gallery_image(test_db)
    
    # 发送请求
    response = client.get("/api/gallery")
    
    # 验证响应
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1


def test_get_image_by_id(client, test_db):
    """测试根据ID获取画廊图片"""
    # 创建测试数据
    from tests.conftest import create_test_gallery_image
    image = create_test_gallery_image(test_db)
    
    # 发送请求
    response = client.get(f"/api/gallery/{image.id}")
    
    # 验证响应
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == image.id
    assert data["title"] == image.title
    assert data["image_url"] == image.image_url
    assert data["category"] == image.category


def test_get_nonexistent_image(client):
    """测试获取不存在的画廊图片"""
    response = client.get("/api/gallery/999")
    assert response.status_code == 404


def test_get_images_by_category(client, test_db):
    """测试根据分类获取画廊图片"""
    # 创建测试数据
    from tests.conftest import create_test_gallery_image
    image = create_test_gallery_image(test_db)
    
    # 按分类查询
    response = client.get(f"/api/gallery?category={image.category}")
    
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    # 验证所有返回的图片都属于指定分类
    for item in data:
        assert item["category"] == image.category


def test_get_categories(client):
    """测试获取所有分类"""
    response = client.get("/api/gallery/categories")
    
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    # 检查是否包含预定义的分类
    assert "日常生活" in data
    assert "全部" in data


def test_create_gallery_image(client):
    """测试创建画廊图片"""
    image_data = {
        "title": "测试创建图片",
        "image_url": "https://example.com/new_image.jpg",
        "category": "日常生活"
    }
    
    response = client.post("/api/gallery", json=image_data)
    
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == image_data["title"]
    assert data["image_url"] == image_data["image_url"]
    assert data["category"] == image_data["category"]
    assert "id" in data


def test_create_image_invalid_category(client):
    """测试使用无效分类创建画廊图片"""
    invalid_data = {
        "title": "无效分类测试",
        "image_url": "https://example.com/valid.jpg",
        "category": "不存在的分类"
    }
    
    response = client.post("/api/gallery", json=invalid_data)
    assert response.status_code == 400  # Bad Request


def test_update_gallery_image(client, test_db):
    """测试更新画廊图片"""
    # 创建测试数据
    from tests.conftest import create_test_gallery_image
    image = create_test_gallery_image(test_db)
    
    update_data = {
        "title": "更新后的图片标题",
        "category": "旅行记忆"
    }
    
    response = client.put(f"/api/gallery/{image.id}", json=update_data)
    
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == image.id
    assert data["title"] == update_data["title"]
    assert data["category"] == update_data["category"]
    assert data["image_url"] == image.image_url  # 未更新的字段保持不变


def test_delete_gallery_image(client, test_db):
    """测试删除画廊图片"""
    # 创建测试数据
    from tests.conftest import create_test_gallery_image
    image = create_test_gallery_image(test_db)
    
    # 删除图片
    response = client.delete(f"/api/gallery/{image.id}")
    
    assert response.status_code == 204
    
    # 验证图片已被删除
    response = client.get(f"/api/gallery/{image.id}")
    assert response.status_code == 404
