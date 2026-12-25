# Seedream MCP Server 本地使用指南

## 前置要求

1. **Python 环境**
   - Python 3.8+
   - pip 包管理器

2. **API 密钥**
   - 获取 Seedream API 密钥
   - 密钥格式：`83404294-7788-4b18-bfc8-e6b00353727c`

## 安装步骤

### 1. 克隆项目
```bash
git clone <repository-url>
cd MCP_JiMeng
```

### 2. 创建虚拟环境
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# 或 .venv\Scripts\activate  # Windows
```

### 3. 安装依赖
```bash
pip install -e .
```

## 配置 Trae

### 方法一：通过环境变量

1. **设置环境变量**
   ```bash
   export SEEDREAM_API_KEY="你的API密钥"
   ```

2. **启动 MCP Server**
   ```bash
   PYTHONPATH=/Users/wangyubo/github-resp/MCP_JiMeng/src fastmcp dev src/mcp_server_seedream/server.py
   ```

### 方法二：在 Trae 中配置

1. 打开 Trae 设置
2. 找到 MCP 配置部分
3. 添加新的 MCP Server：
   ```json
   {
     "mcpServers": {
       "seedream": {
         "command": "python",
         "args": [
           "-m",
           "fastmcp",
           "dev",
           "src/mcp_server_seedream/server.py"
         ],
         "env": {
           "PYTHONPATH": "/Users/wangyubo/github-resp/MCP_JiMeng/src",
           "SEEDREAM_API_KEY": "你的API密钥"
         }
       }
     }
   }
   ```

## 可用工具

### 1. generate_image - 文生图
**参数：**
- `prompt` (必需): 图片描述
- `model`: AI模型 (默认: doubao-seedream-4-0-250828)
- `width`: 图片宽度 (默认: 1024)
- `height`: 图片高度 (默认: 1024)
- `steps`: 生成步数 (默认: 28)
- `cfg_scale`: CFG缩放 (默认: 5)
- `seed`: 随机种子
- `response_format`: 响应格式 (默认: b64_json)

**示例：**
```
生成一张日落的图片
```

### 2. generate_image_sequence - 批量图片生成
**参数：**
- `prompts` (必需): 图片描述列表
- `model`: AI模型 (默认: doubao-seedream-4-0-250828)
- `width`: 图片宽度 (默认: 1024)
- `height`: 图片高度 (默认: 1024)
- `steps`: 生成步数 (默认: 28)
- `cfg_scale`: CFG缩放 (默认: 5)
- `seed`: 随机种子
- `response_format`: 响应格式 (默认: b64_json)

**示例：**
```
生成三张不同季节的风景图片
```

## 故障排除

### 常见问题

1. **API 密钥错误**
   - 错误信息：`SEEDREAM_API_KEY environment variable is not set`
   - 解决方案：确保环境变量已正确设置

2. **模型不存在**
   - 错误信息：`The model or endpoint does not exist`
   - 解决方案：检查模型名称是否正确

3. **服务器启动失败**
   - 检查 Python 路径是否正确
   - 确认依赖已安装

### 调试模式

启动时添加详细日志：
```bash
PYTHONPATH=/Users/wangyubo/github-resp/MCP_JiMeng/src SEEDREAM_API_KEY="你的密钥" fastmcp dev src/mcp_server_seedream/server.py --verbose
```

## 功能特点

- ✅ 支持文生图
- ✅ 支持批量图片生成
- ✅ 直接返回 base64 图片数据
- ✅ 支持自定义图片尺寸和质量
- ✅ 完整的错误处理

## 注意事项

1. API 调用有频率限制，请合理使用
2. 图片生成需要一定时间，请耐心等待
3. 建议使用合适的图片尺寸以避免内存问题
4. 定期检查 API 密钥的有效性

## 技术支持

如有问题，请检查：
- 项目文档：`README.md`
- API 文档：`seedream-4.0-api-docs.md`
- 技术规格：`.trae/specs/seedream-mcp/`

---

**当前状态：** ✅ 服务器运行中
**访问地址：** http://localhost:6274