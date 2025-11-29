import requests
import json

def test_api_endpoints():
    """
    测试所有API端点是否正常工作
    """
    base_url = "http://localhost:8000/api"
    endpoints = [
        # 故事时间线相关端点
        {"name": "获取故事时间线", "url": f"{base_url}/stories", "method": "GET"},
        
        # 甜蜜瞬间相关端点
        {"name": "获取甜蜜瞬间", "url": f"{base_url}/moments", "method": "GET"},
        
        # 记忆画廊相关端点
        {"name": "获取记忆画廊", "url": f"{base_url}/gallery", "method": "GET"},
        
        # 倒计时相关端点
        {"name": "获取倒计时", "url": f"{base_url}/countdowns", "method": "GET"},
        
        # API文档检查
        {"name": "API文档界面", "url": "http://localhost:8000/docs", "method": "GET"},
    ]
    
    print("开始测试API端点...\n")
    all_success = True
    
    for endpoint in endpoints:
        print(f"测试: {endpoint['name']} ({endpoint['url']})")
        try:
            if endpoint['method'] == "GET":
                response = requests.get(endpoint['url'], timeout=5)
            else:
                response = requests.post(endpoint['url'], timeout=5)
            
            # 检查状态码
            if response.status_code == 200:
                print(f"✓ 成功: 状态码 {response.status_code}")
                # 尝试解析JSON响应
                try:
                    data = response.json()
                    print(f"  响应数据类型: {type(data).__name__}")
                    if isinstance(data, list):
                        print(f"  数据条数: {len(data)}")
                    elif isinstance(data, dict):
                        print(f"  数据字段数: {len(data.keys())}")
                    # 显示前几个数据项作为示例
                    if isinstance(data, list) and data:
                        print("  前3条数据示例:")
                        for i, item in enumerate(data[:3]):
                            print(f"    [{i+1}] {json.dumps(item, ensure_ascii=False, indent=2)}")
                    print()
                except json.JSONDecodeError:
                    print(f"  ⚠ 警告: 响应不是有效的JSON格式")
                    print(f"  响应内容: {response.text[:100]}...\n")
            else:
                print(f"✗ 失败: 状态码 {response.status_code}")
                print(f"  响应内容: {response.text[:200]}...\n")
                all_success = False
                
        except requests.exceptions.RequestException as e:
            print(f"✗ 错误: {str(e)}")
            print(f"  无法连接到 {endpoint['url']}\n")
            all_success = False
    
    # 测试API文档端点
    print("测试: API文档界面")
    try:
        docs_url = "http://localhost:8000/docs"
        response = requests.get(docs_url, timeout=5)
        if response.status_code == 200:
            print(f"✓ 成功: API文档可访问\n")
        else:
            print(f"✗ 失败: API文档访问失败，状态码 {response.status_code}\n")
            all_success = False
    except Exception as e:
        print(f"✗ 错误: API文档访问错误 - {str(e)}\n")
        all_success = False
    
    # 总体结果
    print("测试完成！")
    if all_success:
        print("🎉 所有API端点测试通过！API服务正常运行。")
    else:
        print("⚠ 部分API端点测试失败，请检查服务状态。")
    
    return all_success

if __name__ == "__main__":
    test_api_endpoints()
