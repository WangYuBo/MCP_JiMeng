# Seedream MCP Server

A Model Context Protocol server for interacting with Seedream 4.0 image generation API, built with FastMCP framework.

## Features

- **generate_image**: Create single images from text prompts
- **generate_image_sequence**: Generate sequential images that form a related series
- Multiple output formats: JSON and Markdown
- Flexible detail levels: concise and detailed
- Comprehensive error handling with actionable suggestions

## Installation

### Prerequisites

- Python 3.10 or higher
- Seedream API token

### Setup

1. Clone this repository:
   ```bash
   git clone <repository-url>
   cd MCP_JiMeng
   ```

2. Install dependencies:
   ```bash
   pip install -e .
   ```

3. Set environment variable:
   ```bash
   export SEEDREAM_API_TOKEN="your-seedream-api-token"
   ```

## Usage

### Development and Testing

Use FastMCP CLI for development and testing:

```bash
# Start development server with MCP Inspector
fastmcp dev src/mcp_server_seedream/server.py
```

This will:
- Start MCP Inspector UI (typically on port 5173)
- Launch proxy server
- Provide interactive debugging interface

### Production Installation

To install in a client application (like Claude Desktop):

```bash
fastmcp install src/mcp_server_seedream/server.py
```

### Available Tools

#### generate_image
Generate single images from text prompts.

**Parameters:**
- `prompt`: Text description (1-4000 characters)
- `model`: AI model (default: "doubao-seedream-4.0")
- `size`: Image dimensions (1024x1024, 1024x1792, 1792x1024, 2048x2048)
- `response_format`: "url" or "b64_json"
- `sequential_generation`: Enable sequential generation
- `format`: Output format ("json" or "markdown")
- `detail`: Detail level ("concise" or "detailed")

**Example:**
```python
generate_image(
    prompt="a majestic dragon flying over mountains",
    size="1024x1024",
    format="markdown",
    detail="concise"
)
```

#### generate_image_sequence
Generate sequential images from a single prompt.

**Parameters:**
- `prompt`: Text description (1-4000 characters)
- `max_images`: Number of images (1-15)
- `model`: AI model (default: "doubao-seedream-4.0")
- `size`: Image dimensions (1024x1024, 1024x1792, 1792x1024, 2048x2048)
- `response_format`: "url" or "b64_json"
- `format`: Output format ("json" or "markdown")
- `detail`: Detail level ("concise" or "detailed")

**Example:**
```python
generate_image_sequence(
    prompt="story of a robot exploring a forest",
    max_images=4,
    format="json",
    detail="detailed"
)
```

## Configuration

### Environment Variables

- `SEEDREAM_API_TOKEN`: Your Seedream API token (required)

### Transport Protocol

The server uses STDIO transport by default, which is ideal for:
- Integration with Trae IDE
- Claude Desktop integration
- Local development
- Simplified deployment

For remote access, you can configure HTTP transport:
```python
# In server.py
mcp.run(transport="http", host="127.0.0.1", port=8000)
```

## Error Handling

The server provides comprehensive error handling:

- **Validation Errors**: Clear messages for invalid inputs
- **API Errors**: Specific suggestions for API-related issues
- **Rate Limiting**: Clear wait time recommendations
- **Authentication**: Guidance for token setup

All error messages include actionable suggestions for resolution.

## Development

### Project Structure

```
src/mcp_server_seedream/
├── server.py              # Main server file
├── models.py              # Pydantic models for tool inputs
├── tools/
│   ├── __init__.py
│   ├── generate_image.py  # Single image generation tool
│   └── generate_sequence.py # Sequential image generation tool
└── utils/
    ├── __init__.py
    ├── api_client.py      # API request handling
    ├── errors.py          # Custom exception classes
    ├── formatters.py      # Response formatting
    └── validators.py      # Input validation
```

### Testing

Use FastMCP CLI for testing:

```bash
# Syntax validation
python -m py_compile src/mcp_server_seedream/server.py

# Development testing
fastmcp dev src/mcp_server_seedream/server.py
```

## License

[Add your license information here]