# Seedream MCP 工具设计

## 工具集设计原则

### Agent-Centric 设计
- 工具名称反映任务而非API端点
- 优先考虑Agent的认知负担
- 整合相关操作完成完整工作流

## 核心工具设计

### 1. generate_image (高优先级)

**目的**: 根据文本提示词生成单张图片

**输入参数**:
- `prompt`: string (必需) - 文本提示词
- `size`: string (可选) - 图片尺寸 (1K/2K/4K 或 宽x高)
- `aspect_ratio`: string (可选) - 宽高比预设 (1:1, 16:9, 9:16等)
- `response_format`: string (可选) - 返回格式 (url/b64_json)
- `optimize_mode`: string (可选) - 优化模式 (standard/fast)

**输出**:
- 生成图片的URL或Base64数据
- 图片尺寸信息
- 生成时间戳

### 2. generate_image_sequence (高优先级)

**目的**: 根据文本提示词生成一组内容关联的图片

**输入参数**:
- `prompt`: string (必需) - 文本提示词
- `max_images`: integer (可选) - 最大图片数量 (1-15)
- `size`: string (可选) - 图片尺寸
- `response_format`: string (可选) - 返回格式

**输出**:
- 图片序列的URL或Base64数据数组
- 每张图片的尺寸信息
- 生成统计信息

## 工具协同关系

### 典型工作流
1. 用户提供初始提示词
2. 使用 `generate_image` 直接生成图片

### 响应格式选项
- **concise**: 仅返回核心信息（图片URL/数据）
- **detailed**: 包含完整生成信息和元数据

## 错误处理策略

- API调用失败时提供具体错误信息
- 图片审核失败时继续其他图片生成
- 网络超时自动重试机制
- 参数验证和友好错误提示