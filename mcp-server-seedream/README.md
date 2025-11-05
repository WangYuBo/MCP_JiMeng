# Seedream MCP Server

基于 Seedream API 的 MCP (Master Control Program) 服务器，提供文本到图像生成功能。

## 功能特性

- **文本到图像生成**: 根据文本描述生成高质量图像
- **参考图像生成**: 基于参考图像和文本描述生成新图像  
- **批量图像生成**: 一次性生成多个图像
- **多种输出格式**: 支持 URL 和 Base64 格式
- **可配置参数**: 图像尺寸、水印等参数可配置

## 安装

1. 克隆项目：
```bash
git clone <repository-url>
cd mcp-server-seedream
```

2. 安装依赖：
```bash
pip install -e .
```

3. 设置环境变量：
```bash
export VOLCENGINE_API_KEY="your-api-key-here"
```

## 运行

### 开发模式
```bash
cd src/mcp_server_seedream
python server.py
```

### 使用 FastMCP
```bash
fastmcp dev src/mcp_server_seedream/server.py
```

## 可用工具

### 1. generate_image_from_text
根据文本描述生成图像。

**参数:**
- `prompt`: 文本描述 (必需)
- `size`: 图像尺寸 (默认: "2K")
- `response_format`: 返回格式 (默认: "url")
- `watermark`: 是否添加水印 (默认: true)
- `sequential_image_generation`: 组图生成模式 (默认: "disabled", 可选: "auto")
- `max_images`: 最大生成图片数量 (1-15, 仅当 sequential_image_generation="auto" 时生效)
- `optimize_prompt_mode`: 提示词优化模式 (默认: "standard", 可选: "fast")
- `stream`: 流式输出模式 (默认: false)

### 2. generate_image_from_reference
基于参考图像和文本描述生成新图像。

**参数:**
- `prompt`: 文本描述 (必需)
- `image`: 参考图像的 Base64 编码 (必需)
- `size`: 图像尺寸 (默认: "2K")
- `response_format`: 返回格式 (默认: "url")
- `watermark`: 是否添加水印 (默认: true)
- `sequential_image_generation`: 组图生成模式 (默认: "disabled", 可选: "auto")
- `max_images`: 最大生成图片数量 (1-15, 仅当 sequential_image_generation="auto" 时生效)
- `optimize_prompt_mode`: 提示词优化模式 (默认: "standard", 可选: "fast")
- `stream`: 流式输出模式 (默认: false)

### 3. generate_sequential_images
根据一系列文本描述生成多个图像。

**参数:**
- `prompts`: 文本描述列表 (必需)
- `size`: 图像尺寸 (默认: "2K")
- `response_format`: 返回格式 (默认: "url")
- `watermark`: 是否添加水印 (默认: true)
- `optimize_prompt_mode`: 提示词优化模式 (默认: "standard", 可选: "fast")
- `stream`: 流式输出模式 (默认: false)

## 配置

### 环境变量
- `VOLCENGINE_API_KEY`: 火山引擎 API Key (必需)

### 传输协议
默认使用 `streamhttp` 协议，在 `127.0.0.1:8000` 上运行。

## 许可证

MIT License