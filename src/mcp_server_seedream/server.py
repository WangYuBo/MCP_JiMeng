"""Main MCP server for Seedream image generation."""

from fastmcp import FastMCP

# Import tools to register them with the server
from mcp_server_seedream.tools.generate_image import generate_image
from mcp_server_seedream.tools.generate_sequence import generate_image_sequence


# Create FastMCP instance
mcp = FastMCP(
    name="Seedream MCP Server",
    instructions="""
A Model Context Protocol server for interacting with Seedream 4.0 image generation API.

This server provides tools for:
- **generate_image**: Create single images from text prompts
- **generate_image_sequence**: Generate sequential images that form a related series

Key Features:
- Support for multiple image sizes (1024x1024, 1024x1792, 1792x1024, 2048x2048)
- Both URL and base64 response formats
- JSON and Markdown output options
- Concise and detailed detail levels
- Comprehensive error handling with actionable suggestions

Usage Examples:
- Generate concept art and illustrations
- Create storyboard sequences
- Design visual content for presentations
- Generate multiple variations of a concept

Environment Variables:
- SEEDREAM_API_TOKEN: Your Seedream API token (required)

Error Handling:
- All errors include specific suggestions for resolution
- Rate limiting with clear wait times
- Input validation with helpful error messages
"""
)

# Register tools
mcp.tool(generate_image)
mcp.tool(generate_image_sequence)


if __name__ == "__main__":
    # Run with STDIO transport (default for Claude Desktop/Trae IDE)
    mcp.run()
    
    # Alternative: Run with HTTP transport for remote access
    # mcp.run(transport="http", host="127.0.0.1", port=8000)