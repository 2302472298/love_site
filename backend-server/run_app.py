import os
import sys
import logging
from app.main import app
import uvicorn

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

if __name__ == "__main__":
    print("正在启动应用...")
    print(f"当前工作目录: {os.getcwd()}")
    print(f"Python路径: {sys.path}")
    
    try:
        # 使用更明确的配置
        config = uvicorn.Config(
            "app.main:app",
            host="0.0.0.0",  # 使用0.0.0.0而不是127.0.0.1
            port=8000,
            reload=False,
            log_level="info"
        )
        server = uvicorn.Server(config)
        
        print("启动服务器...")
        server.run()
        
    except KeyboardInterrupt:
        print("\n服务被用户中断")
    except Exception as e:
        print(f"启动失败: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
