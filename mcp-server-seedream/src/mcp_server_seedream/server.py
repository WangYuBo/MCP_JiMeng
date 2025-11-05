from fastmcp import FastMCP

# 初始化 FastMCP 实例
mcp = FastMCP(
    name="Seedream MCP Server",
    instructions="A MCP server for interacting with Seedream API to generate images."
)

# 导入并注册工具
from mcp_server_seedream.tools import generate_image_from_text, generate_image_from_reference, generate_sequential_images

# 手动注册工具到 mcp 实例
mcp.add_tool(generate_image_from_text)
mcp.add_tool(generate_image_from_reference)
mcp.add_tool(generate_sequential_images)

if __name__ == "__main__":
    # 使用 HTTP 传输协议运行 MCP Server
    mcp.run(transport="http", host="127.0.0.1", port=8000)