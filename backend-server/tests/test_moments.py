import pytest


def test_get_moments(client, test_db):
    """测试获取所有甜蜜瞬间"""
    # 创建测试数据
    from tests.conftest import create_test_moment
    create_test_moment(test_db)
    
    # 发送请求
    response = client.get("/api/moments")
    
    # 验证响应
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1


def test_get_moment_by_id(client, test_db):
    """测试根据ID获取甜蜜瞬间"""
    # 创建测试数据
    from tests.conftest import create_test_moment
    moment = create_test_moment(test_db)
    
    # 发送请求
    response = client.get(f"/api/moments/{moment.id}")
    
    # 验证响应
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == moment.id
    assert data["title"] == moment.title
    assert data["image_url"] == moment.image_url


def test_get_nonexistent_moment(client):
    """测试获取不存在的甜蜜瞬间"""
    response = client.get("/api/moments/999")
    assert response.status_code == 404


def test_create_moment(client):
    """测试创建甜蜜瞬间"""
    moment_data = {
        "title": "测试创建瞬间",
        "description": "创建瞬间的测试",
        "image_url": "https://example.com/new_moment.jpg",
        "date": "2024-02-01",
        "aspect_ratio": "16:9"
    }
    
    response = client.post("/api/moments", json=moment_data)
    
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == moment_data["title"]
    assert data["description"] == moment_data["description"]
    assert data["image_url"] == moment_data["image_url"]
    assert data["date"] == moment_data["date"]
    assert data["aspect_ratio"] == moment_data["aspect_ratio"]
    assert "id" in data


def test_create_moment_invalid_url(client):
    """测试使用无效URL创建甜蜜瞬间"""
    invalid_data = {
        "title": "无效URL测试",
        "description": "URL格式无效",
        "image_url": "not-a-valid-url",
        "date": "2024-02-01"
    }
    
    response = client.post("/api/moments", json=invalid_data)
    assert response.status_code == 400  # Bad Request


def test_update_moment(client, test_db):
    """测试更新甜蜜瞬间"""
    # 创建测试数据
    from tests.conftest import create_test_moment
    moment = create_test_moment(test_db)
    
    update_data = {
        "title": "更新后的瞬间标题",
        "image_url": "https://example.com/updated.jpg"
    }
    
    response = client.put(f"/api/moments/{moment.id}", json=update_data)
    
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == moment.id
    assert data["title"] == update_data["title"]
    assert data["image_url"] == update_data["image_url"]
    assert data["description"] == moment.description  # 未更新的字段保持不变


def test_delete_moment(client, test_db):
    """测试删除甜蜜瞬间"""
    # 创建测试数据
    from tests.conftest import create_test_moment
    moment = create_test_moment(test_db)
    
    # 删除瞬间
    response = client.delete(f"/api/moments/{moment.id}")
    
    assert response.status_code == 204
    
    # 验证瞬间已被删除
    response = client.get(f"/api/moments/{moment.id}")
    assert response.status_code == 404
