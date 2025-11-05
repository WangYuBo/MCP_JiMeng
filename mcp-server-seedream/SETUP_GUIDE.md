# Seedream MCP Server 环境配置指南

## 系统要求

- Python 3.8 或更高版本
- pip（Python 包管理器）
- 可用的互联网连接

## 环境配置步骤

### 1. 克隆项目（如果尚未克隆）

```bash
git clone <repository-url>
cd mcp-server-seedream
```

### 2. 创建虚拟环境（推荐）

#### 使用 venv（Python 内置）

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Linux/macOS:
source venv/bin/activate
# Windows:
venv\Scripts\activate
```

#### 使用 conda（可选）

```bash
# 创建 conda 环境
conda create -n seedream-mcp python=3.9
conda activate seedream-mcp
```

### 3. 安装项目依赖

项目使用 `pyproject.toml` 进行依赖管理：

```bash
# 使用 pip 安装项目
pip install -e .

# 或者安装到开发模式
pip install -e ".[dev]"
```

### 4. 设置 API 密钥

Seedream API 需要火山引擎的 API 密钥：

#### Linux/macOS

```bash
export VOLCENGINE_API_KEY="your-api-key-here"
```

#### Windows (PowerShell)

```powershell
$env:VOLCENGINE_API_KEY="your-api-key-here"
```

#### Windows (Command Prompt)

```cmd
set VOLCENGINE_API_KEY=your-api-key-here
```

#### 永久设置（推荐）

将环境变量添加到 shell 配置文件中：

**bash/zsh (~/.bashrc, ~/.zshrc):**
```bash
export VOLCENGINE_API_KEY="your-api-key-here"
```

**PowerShell ($PROFILE):**
```powershell
$env:VOLCENGINE_API_KEY="your-api-key-here"
```

### 5. 验证安装

运行测试脚本来验证环境配置：

```bash
python test_server.py
```

如果看到以下输出，说明环境配置成功：
```
✅ 所有模块导入成功
✅ 已注册工具数量: 3
  - generate_image_from_text
  - generate_image_from_reference  
  - generate_sequential_images
✅ 服务器配置检查通过
```

## 运行 MCP Server

### 方式 1：直接运行

```bash
cd src/mcp_server_seedream
python server.py
```

### 方式 2：使用 FastMCP（推荐）

```bash
# 安装 FastMCP CLI（如果尚未安装）
pip install fastmcp

# 开发模式运行
fastmcp dev src/mcp_server_seedream/server.py
```

### 方式 3：生产模式

```bash
# 构建和安装
pip install .

# 运行
fastmcp run mcp_server_seedream.server:mcp
```

## 故障排除

### 常见问题

1. **导入错误**
   - 确保在项目根目录运行
   - 检查虚拟环境是否激活
   - 重新安装依赖：`pip install -e .`

2. **API 密钥错误**
   - 验证环境变量是否正确设置：`echo $VOLCENGINE_API_KEY`
   - 检查 API 密钥是否有效

3. **端口冲突**
   - 默认端口是 8000
   - 可以在 `server.py` 中修改端口号

4. **依赖安装失败**
   - 更新 pip：`pip install --upgrade pip`
   - 使用国内镜像源：
     ```bash
     pip install -e . -i https://pypi.tuna.tsinghua.edu.cn/simple/
     ```

### 验证 API 密钥

创建一个简单的测试脚本来验证 API 密钥：

```python
import os
import volcenginesdkarkruntime

api_key = os.getenv("VOLCENGINE_API_KEY")
if not api_key:
    print("❌ VOLCENGINE_API_KEY 环境变量未设置")
else:
    print("✅ API 密钥已设置")
    
    # 测试 API 连接
    try:
        client = volcenginesdkarkruntime.ArkRuntime(
            ak=api_key,
            sk=""  # Seedream API 只需要 AK
        )
        print("✅ API 客户端创建成功")
    except Exception as e:
        print(f"❌ API 客户端创建失败: {e}")
```

## 在 Trae IDE 中配置

1. 打开 Trae IDE
2. 进入 MCP 配置页面
3. 添加新的 MCP Server
4. 配置服务器地址：`http://localhost:8000`
5. 保存并重启 Trae

## 开发环境建议

### 推荐的 IDE 扩展

- Python 扩展
- Pylance（类型检查）
- Black Formatter（代码格式化）
- isort（导入排序）

### 开发工具

```bash
# 安装开发依赖
pip install black isort pytest

# 格式化代码
black src/
isort src/

# 运行测试
pytest
```

## 下一步

环境配置完成后，您可以：

1. 运行 MCP Server
2. 在 Trae IDE 中测试工具
3. 查看生成的图像
4. 根据需求调整参数

如有问题，请参考项目 README.md 或创建 issue。