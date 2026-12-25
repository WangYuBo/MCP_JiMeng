"""Response formatting utilities for Seedream MCP Server."""

import json
from typing import Any, Literal, Dict


CHARACTER_LIMIT = 25000 * 4  # ~25k tokens


def format_response(
    data: Any,
    format: Literal["json", "markdown"] = "json",
    detail: Literal["concise", "detailed"] = "concise"
) -> str:
    """Format response data.

    Args:
        data: Data to format
        format: Output format ("json" or "markdown")
        detail: Detail level ("concise" or "detailed")

    Returns:
        Formatted string
    """
    if format == "json":
        if detail == "concise":
            result = json.dumps(extract_concise_data(data), indent=2)
        else:
            result = json.dumps(data, indent=2)
    else:  # markdown
        if detail == "concise":
            result = format_markdown_concise(data)
        else:
            result = format_markdown_detailed(data)

    # Check character limit
    if len(result) > CHARACTER_LIMIT:
        result = truncate_response(result, CHARACTER_LIMIT)

    return result


def truncate_response(text: str, max_chars: int) -> str:
    """Truncate response that exceeds character limit."""
    truncated = text[:max_chars]
    return f"""{truncated}

... [Response truncated due to length]

To get complete info:
1. Use more specific filters
2. Request smaller batches
3. Use 'concise' detail level"""


def extract_concise_data(data: Any) -> Any:
    """Extract concise data from API response."""
    if isinstance(data, dict):
        # For image generation responses
        if "data" in data:
            concise_data = {
                "created": data.get("created"),
                "images": []
            }
            
            for item in data["data"]:
                if isinstance(item, dict):
                    concise_image = {
                        "url": item.get("url"),
                        "b64_json": item.get("b64_json"),
                        "revised_prompt": item.get("revised_prompt")
                    }
                    concise_data["images"].append(concise_image)
            
            return concise_data
        
        # For error responses
        if "error" in data:
            return {
                "error": {
                    "message": data["error"].get("message"),
                    "code": data["error"].get("code")
                }
            }
    
    return data


def format_markdown_concise(data: Any) -> str:
    """Format data as concise markdown."""
    if isinstance(data, dict) and "data" in data:
        images = data.get("data", [])
        created = data.get("created", "")
        
        result = f"# Generated Images ({len(images)} total)\n\n"
        
        for i, image in enumerate(images, 1):
            result += f"## Image {i}\n"
            
            if image.get("b64_json"):
                result += f"![Generated Image {i}](data:image/png;base64,{image['b64_json']})\n"
            elif image.get("url"):
                result += f"![Generated Image {i}]({image['url']})\n"
            
            if image.get("revised_prompt"):
                result += f"**Revised Prompt:** {image['revised_prompt']}\n"
            
            result += "\n"
        
        if created:
            result += f"*Generated at: {created}*\n"
        
        return result
    
    return f"```json\n{json.dumps(data, indent=2)}\n```"


def format_markdown_detailed(data: Any) -> str:
    """Format data as detailed markdown."""
    if isinstance(data, dict) and "data" in data:
        images = data.get("data", [])
        created = data.get("created", "")
        
        result = f"# Seedream Image Generation Results\n\n"
        
        if created:
            result += f"**Creation Time:** {created}\n\n"
        
        result += f"**Total Images Generated:** {len(images)}\n\n"
        
        for i, image in enumerate(images, 1):
            result += f"## Image {i}\n"
            
            if image.get("b64_json"):
                result += f"**Base64 Data:** [Available - {len(image['b64_json'])} characters]\n"
                result += f"![Generated Image {i}](data:image/png;base64,{image['b64_json']})\n"
            elif image.get("url"):
                result += f"**Image URL:** {image['url']}\n"
                result += f"![Generated Image {i}]({image['url']})\n"
            
            if image.get("revised_prompt"):
                result += f"**Revised Prompt:** {image['revised_prompt']}\n"
            
            result += "\n"
        
        return result
    
    return f"```json\n{json.dumps(data, indent=2)}\n```"