import pytest


def test_get_countdowns(client, test_db):
    """测试获取所有倒计时"""
    # 创建测试数据
    from tests.conftest import create_test_countdown
    create_test_countdown(test_db)
    
    # 发送请求
    response = client.get("/api/countdowns")
    
    # 验证响应
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1


def test_get_countdown_by_id(client, test_db):
    """测试根据ID获取倒计时"""
    # 创建测试数据
    from tests.conftest import create_test_countdown
    countdown = create_test_countdown(test_db)
    
    # 发送请求
    response = client.get(f"/api/countdowns/{countdown.id}")
    
    # 验证响应
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == countdown.id
    assert data["title"] == countdown.title
    assert data["description"] == countdown.description
    assert data["date"] == countdown.date


def test_get_nonexistent_countdown(client):
    """测试获取不存在的倒计时"""
    response = client.get("/api/countdowns/999")
    assert response.status_code == 404


def test_create_countdown(client):
    """测试创建倒计时"""
    countdown_data = {
        "title": "测试创建倒计时",
        "description": "创建倒计时的测试",
        "date": "2024-12-31"
    }
    
    response = client.post("/api/countdowns", json=countdown_data)
    
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == countdown_data["title"]
    assert data["description"] == countdown_data["description"]
    assert data["date"] == countdown_data["date"]
    assert "id" in data


def test_create_countdown_invalid_date(client):
    """测试使用无效日期格式创建倒计时"""
    invalid_data = {
        "title": "无效日期测试",
        "description": "日期格式无效",
        "date": "2024/13/31"  # 无效的日期格式
    }
    
    response = client.post("/api/countdowns", json=invalid_data)
    assert response.status_code == 400  # Bad Request


def test_update_countdown(client, test_db):
    """测试更新倒计时"""
    # 创建测试数据
    from tests.conftest import create_test_countdown
    countdown = create_test_countdown(test_db)
    
    update_data = {
        "title": "更新后的倒计时标题",
        "date": "2025-01-01"
    }
    
    response = client.put(f"/api/countdowns/{countdown.id}", json=update_data)
    
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == countdown.id
    assert data["title"] == update_data["title"]
    assert data["date"] == update_data["date"]
    assert data["description"] == countdown.description  # 未更新的字段保持不变


def test_delete_countdown(client, test_db):
    """测试删除倒计时"""
    # 创建测试数据
    from tests.conftest import create_test_countdown
    countdown = create_test_countdown(test_db)
    
    # 删除倒计时
    response = client.delete(f"/api/countdowns/{countdown.id}")
    
    assert response.status_code == 204
    
    # 验证倒计时已被删除
    response = client.get(f"/api/countdowns/{countdown.id}")
    assert response.status_code == 404
