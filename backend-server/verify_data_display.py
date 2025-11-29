import requests
import json
import time

def test_all_endpoints():
    """测试所有API端点并验证数据是否正常返回"""
    endpoints = [
        ("故事时间线", "/api/stories"),
        ("甜蜜瞬间", "/api/moments"),
        ("记忆画廊", "/api/gallery"),
        ("倒计时", "/api/countdowns")
    ]
    
    print("=== 开始测试API端点数据 ===\n")
    
    for name, endpoint in endpoints:
        url = f"http://localhost:8000{endpoint}"
        try:
            response = requests.get(url)
            response.raise_for_status()
            
            data = response.json()
            
            print(f"✅ {name} ({url})")
            print(f"   状态码: {response.status_code}")
            print(f"   返回数据类型: {type(data).__name__}")
            print(f"   数据数量: {len(data) if isinstance(data, list) else '单个对象'}")
            
            # 显示部分数据
            if isinstance(data, list) and len(data) > 0:
                print("   部分数据示例:")
                sample = data[:2]  # 显示前2条数据
                print(f"   {json.dumps(sample, ensure_ascii=False, indent=4)}")
            elif isinstance(data, dict):
                print("   数据内容:")
                print(f"   {json.dumps(data, ensure_ascii=False, indent=4)}")
            else:
                print("   数据内容:", data)
            
            print()
            
        except requests.exceptions.RequestException as e:
            print(f"❌ {name} ({url})")
            print(f"   错误: {str(e)}")
            print()
    
    print("=== 测试完成 ===")
    print("\n所有API端点测试完成。如果所有端点都返回200状态码并显示数据，")
    print("则表示后端服务运行正常，数据可以被正常访问。")
    print("\n请在浏览器中访问 http://localhost:5173/ 查看前端展示效果。")

if __name__ == "__main__":
    print("正在连接后端服务...")
    time.sleep(1)
    test_all_endpoints()