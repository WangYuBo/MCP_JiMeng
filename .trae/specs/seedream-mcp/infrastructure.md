# Seedream MCP 基础设施设计

## 1. API 请求辅助函数

### 1.1 统一请求函数

```python
def make_api_request(
    endpoint: str,
    payload: dict,
    max_retries: int = 3,
    timeout: int = 60
) -> dict:
    """
    统一的API请求函数
    
    Args:
        endpoint: API端点路径
        payload: 请求体数据
        max_retries: 最大重试次数
        timeout: 请求超时时间（秒）
        
    Returns:
        API响应数据
        
    Raises:
        APIConnectionError: 连接错误
        APIError: API错误
        RateLimitError: 频率限制错误
    """
    
    # 获取API配置
    api_key = os.getenv('SEEDREAM_API_KEY')
    base_url = os.getenv('SEEDREAM_API_BASE_URL', 'https://ark.cn-beijing.volces.com/api/v3')
    
    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    }
    
    url = f"{base_url}/{endpoint}"
    
    for attempt in range(max_retries):
        try:
            response = requests.post(
                url,
                headers=headers,
                json=payload,
                timeout=timeout
            )
            
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 429:
                # 频率限制，等待后重试
                retry_after = int(response.headers.get('Retry-After', 60))
                time.sleep(retry_after)
                continue
            elif response.status_code >= 500:
                # 服务器错误，等待后重试
                time.sleep(2 ** attempt)  # 指数退避
                continue
            else:
                # 客户端错误，不重试
                error_data = response.json()
                raise APIError(
                    code=error_data.get('error', {}).get('code', 'UNKNOWN_ERROR'),
                    message=error_data.get('error', {}).get('message', 'Unknown error')
                )
                
        except requests.exceptions.Timeout:
            if attempt == max_retries - 1:
                raise APIConnectionError("Request timeout after multiple retries")
        except requests.exceptions.ConnectionError:
            if attempt == max_retries - 1:
                raise APIConnectionError("Connection error after multiple retries")
    
    raise APIConnectionError("Max retries exceeded")
```

### 1.2 图片生成专用函数

```python
def generate_image_request(
    prompt: str,
    model: str = "doubao-seedream-4.0",
    size: str = "2048x2048",
    response_format: str = "url",
    optimize_mode: str = "standard",
    sequential_generation: str = "disabled"
) -> dict:
    """
    图片生成请求包装函数
    
    Args:
        prompt: 图片生成提示词
        model: 模型名称
        size: 图片尺寸
        response_format: 返回格式
        optimize_mode: 优化模式
        sequential_generation: 序列生成模式
        
    Returns:
        图片生成响应
    """
    
    # 验证输入参数
    validate_prompt(prompt)
    validate_size(size)
    
    payload = {
        "model": model,
        "prompt": prompt,
        "size": size,
        "response_format": response_format,
        "sequential_image_generation": sequential_generation
    }
    
    # 图生图功能不需要优化选项
    
    return make_api_request("images/generations", payload)
```

### 1.3 序列生成专用函数

```python
def generate_sequence_request(
    prompt: str,
    max_images: int = 4,
    model: str = "doubao-seedream-4.0",
    size: str = "2048x2048",
    response_format: str = "url"
) -> dict:
    """
    图片序列生成请求包装函数
    
    Args:
        prompt: 序列生成提示词
        max_images: 最大图片数量
        model: 模型名称
        size: 图片尺寸
        response_format: 返回格式
        
    Returns:
        序列生成响应
    """
    
    validate_prompt(prompt)
    validate_max_images(max_images)
    
    payload = {
        "model": model,
        "prompt": prompt,
        "size": size,
        "response_format": response_format,
        "sequential_image_generation": "auto",
        "sequential_image_generation_options": {
            "max_images": max_images
        }
    }
    
    return make_api_request("images/generations", payload)
```

## 2. 错误处理机制

### 2.1 自定义异常类

```python
class SeedreamMCPError(Exception):
    """基础异常类"""
    def __init__(self, code: str, message: str, details: dict = None):
        self.code = code
        self.message = message
        self.details = details or {}
        super().__init__(f"{code}: {message}")

class APIConnectionError(SeedreamMCPError):
    """API连接错误"""
    def __init__(self, message: str):
        super().__init__("API_CONNECTION_ERROR", message)

class APIError(SeedreamMCPError):
    """API错误"""
    def __init__(self, code: str, message: str):
        super().__init__(code, message)

class ValidationError(SeedreamMCPError):
    """输入验证错误"""
    def __init__(self, field: str, message: str):
        super().__init__("VALIDATION_ERROR", f"{field}: {message}")

class RateLimitError(SeedreamMCPError):
    """频率限制错误"""
    def __init__(self, retry_after: int = None):
        message = "Rate limit exceeded"
        if retry_after:
            message += f", retry after {retry_after} seconds"
        super().__init__("RATE_LIMIT_ERROR", message)
```

### 2.2 输入验证函数

```python
def validate_prompt(prompt: str) -> None:
    """验证提示词"""
    if not prompt or not prompt.strip():
        raise ValidationError("prompt", "Prompt cannot be empty")
    
    # 检查长度限制（约300汉字或600英文单词）
    if len(prompt) > 900:  # 保守估计
        raise ValidationError("prompt", "Prompt too long, maximum 300 Chinese characters or 600 English words")

def validate_size(size: str) -> None:
    """验证图片尺寸"""
    if not size:
        return
    
    # 支持的分辨率格式
    if 'x' in size:
        # 像素格式：宽x高
        try:
            width, height = map(int, size.split('x'))
            if width < 720 or height < 720 or width > 4096 or height > 4096:
                raise ValidationError("size", "Size must be between 720x720 and 4096x4096")
            if width / height < 1/16 or width / height > 16:
                raise ValidationError("size", "Aspect ratio must be between 1:16 and 16:1")
        except ValueError:
            raise ValidationError("size", "Invalid size format, use 'WxH' like '2048x2048'")
    else:
        # 分辨率格式：1K, 2K, 4K
        valid_resolutions = ['1K', '2K', '4K']
        if size not in valid_resolutions:
            raise ValidationError("size", f"Invalid resolution, must be one of {valid_resolutions}")

def validate_max_images(max_images: int) -> None:
    """验证最大图片数量"""
    if max_images < 1 or max_images > 15:
        raise ValidationError("max_images", "Maximum images must be between 1 and 15")


```

### 2.3 错误处理装饰器

```python
def handle_errors(func):
    """错误处理装饰器"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except SeedreamMCPError as e:
            # 已知错误，直接返回
            return format_error_response(e)
        except Exception as e:
            # 未知错误，记录并返回通用错误
            logger.error(f"Unexpected error in {func.__name__}: {str(e)}")
            return format_error_response(
                SeedreamMCPError("INTERNAL_ERROR", "An internal error occurred")
            )
    return wrapper
```

## 3. 响应格式化

### 3.1 成功响应格式化

```python
def format_success_response(
    data: dict,
    format_type: str = "concise",
    tool_name: str = None
) -> dict:
    """
    格式化成功响应
    
    Args:
        data: 原始API响应数据
        format_type: 格式化类型（concise/detailed）
        tool_name: 工具名称
        
    Returns:
        格式化后的响应
    """
    
    if format_type == "concise":
        return format_concise_response(data, tool_name)
    else:
        return format_detailed_response(data, tool_name)

def format_concise_response(data: dict, tool_name: str) -> dict:
    """简洁响应格式"""
    
    if tool_name == "generate_image":
        # 单张图片生成
        image_data = data.get("data", [{}])[0]
        return {
            "success": True,
            "image_url": image_data.get("url"),
            "image_size": image_data.get("size"),
            "model": data.get("model")
        }
    
    elif tool_name == "generate_image_sequence":
        # 图片序列生成
        images = data.get("data", [])
        return {
            "success": True,
            "image_urls": [img.get("url") for img in images if img.get("url")],
            "total_images": len(images),
            "model": data.get("model")
        }
    

    
    else:
        # 默认简洁格式
        return {
            "success": True,
            "data": data
        }

def format_detailed_response(data: dict, tool_name: str) -> dict:
    """详细响应格式"""
    
    usage = data.get("usage", {})
    
    return {
        "success": True,
        "data": data.get("data"),
        "model": data.get("model"),
        "created": data.get("created"),
        "usage": {
            "generated_images": usage.get("generated_images", 0),
            "output_tokens": usage.get("output_tokens", 0),
            "total_tokens": usage.get("total_tokens", 0)
        }
    }
```

### 3.2 错误响应格式化

```python
def format_error_response(error: SeedreamMCPError) -> dict:
    """格式化错误响应"""
    
    # 错误代码到用户友好消息的映射
    error_messages = {
        "API_CONNECTION_ERROR": "无法连接到图片生成服务，请检查网络连接",
        "RATE_LIMIT_ERROR": "请求频率过高，请稍后重试",
        "VALIDATION_ERROR": "输入参数有误，请检查后重试",
        "INVALID_PROMPT": "提示词格式不正确，请修改后重试",
        "INVALID_SIZE": "图片尺寸参数错误",

        "SEQUENCE_LIMIT_EXCEEDED": "图片序列数量超出限制",
        "INTERNAL_ERROR": "服务内部错误，请稍后重试"
    }
    
    user_message = error_messages.get(error.code, error.message)
    
    return {
        "success": False,
        "error": {
            "code": error.code,
            "message": user_message,
            "details": error.details
        }
    }
```

## 4. 配置管理

### 4.1 环境配置

```python
class Config:
    """配置管理类"""
    
    def __init__(self):
        self.api_key = os.getenv('SEEDREAM_API_KEY')
        self.base_url = os.getenv('SEEDREAM_API_BASE_URL', 'https://ark.cn-beijing.volces.com/api/v3')
        self.log_level = os.getenv('LOG_LEVEL', 'INFO')
        self.max_retries = int(os.getenv('MAX_RETRIES', '3'))
        self.request_timeout = int(os.getenv('REQUEST_TIMEOUT', '60'))
    
    def validate(self) -> None:
        """验证配置"""
        if not self.api_key:
            raise ValueError("SEEDREAM_API_KEY environment variable is required")
```

## 5. 日志记录

### 5.1 日志配置

```python
import logging

def setup_logging():
    """设置日志记录"""
    
    log_level = getattr(logging, os.getenv('LOG_LEVEL', 'INFO').upper())
    
    logging.basicConfig(
        level=log_level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler('seedream_mcp.log')
        ]
    )

logger = logging.getLogger('seedream_mcp')
```



## 7. 工具集成示例

### 7.1 完整工具实现示例

```python
@handle_errors
def generate_image_tool(
    prompt: str,
    size: str = "2048x2048",
    response_format: str = "url",
    response_type: str = "concise"
) -> dict:
    """
    生成单张图片工具实现
    """
    
    # 输入验证
    validate_prompt(prompt)
    validate_size(size)
    
    # 调用API
    response = generate_image_request(
        prompt=prompt,
        size=size,
        response_format=response_format
    )
    
    # 格式化响应
    return format_success_response(response, response_type, "generate_image")


```