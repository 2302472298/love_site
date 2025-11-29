import pytest


def test_get_timelines(client, test_db):
    """测试获取所有时间线"""
    # 创建测试数据
    from tests.conftest import create_test_timeline
    create_test_timeline(test_db)
    
    # 发送请求
    response = client.get("/api/timelines")
    
    # 验证响应
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1


def test_get_timeline_by_id(client, test_db):
    """测试根据ID获取时间线"""
    # 创建测试数据
    from tests.conftest import create_test_timeline
    timeline = create_test_timeline(test_db)
    
    # 发送请求
    response = client.get(f"/api/timelines/{timeline.id}")
    
    # 验证响应
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == timeline.id
    assert data["title"] == timeline.title


def test_get_nonexistent_timeline(client):
    """测试获取不存在的时间线"""
    response = client.get("/api/timelines/999")
    assert response.status_code == 404


def test_create_timeline(client):
    """测试创建时间线"""
    timeline_data = {
        "title": "测试创建时间线",
        "description": "创建时间线的测试",
        "date": "2024-01-01"
    }
    
    response = client.post("/api/timelines", json=timeline_data)
    
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == timeline_data["title"]
    assert data["description"] == timeline_data["description"]
    assert data["date"] == timeline_data["date"]
    assert "id" in data


def test_create_timeline_invalid_data(client):
    """测试使用无效数据创建时间线"""
    # 缺少必填字段
    invalid_data = {
        "title": "缺少日期的时间线"
    }
    
    response = client.post("/api/timelines", json=invalid_data)
    assert response.status_code == 422  # Unprocessable Entity


def test_update_timeline(client, test_db):
    """测试更新时间线"""
    # 创建测试数据
    from tests.conftest import create_test_timeline
    timeline = create_test_timeline(test_db)
    
    update_data = {
        "title": "更新后的标题",
        "description": "更新后的描述"
    }
    
    response = client.put(f"/api/timelines/{timeline.id}", json=update_data)
    
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == timeline.id
    assert data["title"] == update_data["title"]
    assert data["description"] == update_data["description"]
    assert data["date"] == timeline.date  # 未更新的字段保持不变


def test_delete_timeline(client, test_db):
    """测试删除时间线"""
    # 创建测试数据
    from tests.conftest import create_test_timeline
    timeline = create_test_timeline(test_db)
    
    # 删除时间线
    response = client.delete(f"/api/timelines/{timeline.id}")
    
    assert response.status_code == 204
    
    # 验证时间线已被删除
    response = client.get(f"/api/timelines/{timeline.id}")
    assert response.status_code == 404
