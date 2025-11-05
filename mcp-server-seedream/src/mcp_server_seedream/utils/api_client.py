import os
import httpx
from volcenginesdkarkruntime import Ark

# 从环境变量获取 API Key
API_KEY = os.getenv("VOLCENGINE_API_KEY")

async def make_api_request(endpoint: str, method: str, data: dict) -> dict:
    """
    向 Seedream API 发送请求的共享客户端。

    Args:
        endpoint (str): API 端点。
        method (str): HTTP 方法。
        data (dict): 请求数据。

    Returns:
        dict: API 响应数据。

    Raises:
        ValueError: 当 API Key 未设置时。
        RuntimeError: 当 API 调用失败时。
    """
    if not API_KEY:
        raise ValueError("未设置 VOLCENGINE_API_KEY 环境变量")

    try:
        # 初始化 SDK 客户端
        client = Ark(api_key=API_KEY)
        
        # 根据端点调用相应的方法
        if endpoint == "images/generations":
            response = client.images.generations.create(**data)
            return response.dict()
        else:
            raise ValueError(f"不支持的端点: {endpoint}")

    except Exception as e:
        raise RuntimeError(f"API 调用失败: {str(e)}")