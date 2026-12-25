# Seedream MCP 服务器规范

## 1. Server 概述

### 1.1 服务器信息
- **MCP Server 名称**: seedream-mcp
- **用途**: 基于字节跳动即梦生图4.0 API的文生图MCP服务器
- **目标集成服务**: 字节跳动即梦生图4.0 API
- **主要使用场景**: 文本到图像生成、图像序列生成、提示词优化

### 1.2 传输协议选择
- **传输协议**: stdio
- **选择理由**: 
  - 主要面向本地AI助手集成（Trae IDE）
  - 单用户本地开发环境使用
  - 无需网络配置和端口管理
  - 安全性更高，本地进程间通信

## 2. 工具规范

### 2.1 generate_image - 生成单张图片

**Tool Name**: `generate_image`

**Purpose**: 根据文本提示词生成单张高质量图片

**Input Schema**:
```json
{
  "type": "object",
  "properties": {
    "prompt": {
      "type": "string",
      "description": "图片生成提示词，建议不超过300个汉字或600个英文单词",
      "examples": ["一只可爱的橘猫在花园里玩耍"]
    },
    "size": {
      "type": "string", 
      "description": "图片尺寸，可选值: 2048x2048, 2560x1440, 1440x2560 等",
      "default": "2048x2048",
      "examples": ["2048x2048", "2560x1440"]
    },
    "response_format": {
      "type": "string",
      "enum": ["url", "b64_json"],
      "description": "返回格式，url为图片链接，b64_json为base64编码",
      "default": "url"
    },
    "optimize_mode": {
      "type": "string",
      "enum": ["standard", "fast"],
      "description": "提示词优化模式",
      "default": "standard"
    }
  },
  "required": ["prompt"]
}
```

**Output Format**: JSON

**Response Options**: 
- `concise`: 仅返回图片URL和基本信息
- `detailed`: 返回完整响应信息，包括使用量统计

**Error Handling**:
- `INVALID_PROMPT`: 提示词过长或格式错误
- `INVALID_SIZE`: 图片尺寸参数错误
- `API_ERROR`: API调用失败
- `RATE_LIMIT`: 请求频率超限

**Tool Annotations**:
- `readOnlyHint`: false
- `destructiveHint`: false
- `idempotentHint`: false
- `openWorldHint`: false

### 2.2 generate_image_sequence - 生成图片序列

**Tool Name**: `generate_image_sequence`

**Purpose**: 生成一组内容关联的图片序列

**Input Schema**:
```json
{
  "type": "object",
  "properties": {
    "prompt": {
      "type": "string",
      "description": "图片生成提示词",
      "examples": ["一个故事的四格漫画：小猫的冒险"]
    },
    "max_images": {
      "type": "integer",
      "description": "最大生成图片数量，范围1-15",
      "minimum": 1,
      "maximum": 15,
      "default": 4
    },
    "size": {
      "type": "string",
      "description": "图片尺寸",
      "default": "2048x2048"
    },
    "response_format": {
      "type": "string",
      "enum": ["url", "b64_json"],
      "default": "url"
    }
  },
  "required": ["prompt"]
}
```

**Output Format**: JSON

**Response Options**: 
- `concise`: 返回图片序列URL列表
- `detailed`: 返回完整序列信息，包括每张图片的状态

**Error Handling**:
- `SEQUENCE_LIMIT_EXCEEDED`: 图片数量超出限制
- `PARTIAL_FAILURE`: 部分图片生成失败

**Tool Annotations**:
- `readOnlyHint`: false
- `destructiveHint`: false
- `idempotentHint`: false
- `openWorldHint`: false



## 3. 共享基础设施

### 3.1 API 请求辅助函数

- `make_api_request()`: 统一的API请求函数
- `handle_errors()`: 错误处理和重试机制
- `format_response()`: 响应格式化

### 3.2 认证管理

- API密钥通过环境变量 `SEEDREAM_API_KEY` 管理
- 自动令牌刷新机制
- 请求签名验证

### 3.3 响应格式化

- 统一的JSON响应格式
- 错误信息标准化
- 使用量统计集成

## 4. 非功能需求

### 4.1 字符限制策略
- **默认限制**: 25,000 tokens
- **图片URL**: 24小时有效期提醒
- **Base64数据**: 自动截断超长响应

### 4.2 速率限制处理
- API调用频率监控
- 自动退避重试机制
- 用户友好的限速提示

### 4.3 超时策略
- **API调用超时**: 60秒
- **图片生成超时**: 120秒
- **序列生成超时**: 300秒

### 4.4 大规模使用支持
- 支持千级用户并发
- 资源使用监控
- 性能指标收集

## 5. 部署配置

### 5.1 传输协议配置
- **协议**: stdio
- **启动命令**: `python seedream_mcp_server.py`
- **环境要求**: Python 3.8+

### 5.2 环境变量
```bash
SEEDREAM_API_KEY=your_api_key_here
SEEDREAM_API_BASE_URL=https://ark.cn-beijing.volces.com/api/v3
LOG_LEVEL=INFO
```

### 5.3 依赖列表
```txt
requests>=2.28.0
pydantic>=1.10.0
mcp>=1.0.0
```

## 6. 评估场景

### 6.1 基础文生图场景
**场景**: 用户需要生成一张猫咪的图片
**工具调用**: `generate_image`
**验证**: 返回有效的图片URL

### 6.2 图片序列生成场景  
**场景**: 用户需要生成一个四格漫画故事
**工具调用**: `generate_image_sequence`
**验证**: 返回4张内容关联的图片



### 6.5 错误处理场景
**场景**: 用户输入过长的提示词
**工具调用**: `generate_image`
**验证**: 返回友好的错误信息和修改建议

## 7. 工具协同工作流

### 7.1 基础文生图工作流
1. `generate_image` - 直接生成图片

### 7.2 故事漫画工作流
1. `generate_image_sequence` - 生成图片序列



## 8. 安全考虑

- API密钥不硬编码，通过环境变量管理
- 输入验证和清理
- 敏感信息过滤
- 请求日志脱敏

## 9. 监控和日志

- 请求成功率监控
- 响应时间统计
- 错误率跟踪
- 使用量分析