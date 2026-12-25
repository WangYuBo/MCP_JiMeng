"""API client for Seedream 4.0 API."""

import os
import asyncio
import httpx
from typing import Any, Dict, Optional
from .errors import handle_api_error, SeedreamMCPError


API_BASE_URL = "https://ark.cn-beijing.volces.com/api/v3/images/generations"


def get_api_token() -> str:
    """Get API token from environment variable."""
    token = os.getenv("SEEDREAM_API_KEY")
    if not token:
        raise SeedreamMCPError(
            message="SEEDREAM_API_KEY environment variable is not set",
            suggestion="Set the SEEDREAM_API_KEY environment variable with your Seedream API key",
            error_code="MISSING_API_KEY"
        )
    return token


async def make_api_request(
    payload: Dict[str, Any],
    retries: int = 3,
    timeout: float = 30.0
) -> Dict[str, Any]:
    """Make a request to Seedream API.

    Args:
        payload: Request payload for Seedream API
        retries: Number of retry attempts
        timeout: Request timeout in seconds

    Returns:
        API response data

    Raises:
        SeedreamMCPError: When API request fails
    """
    api_token = get_api_token()
    headers = {
        "Authorization": f"Bearer {api_token}",
        "Content-Type": "application/json"
    }

    async with httpx.AsyncClient() as client:
        for attempt in range(retries):
            try:
                response = await client.post(
                    API_BASE_URL,
                    headers=headers,
                    json=payload,
                    timeout=timeout
                )
                response.raise_for_status()
                return response.json()
            except Exception as e:
                if attempt == retries - 1:
                    # Last attempt, raise the error
                    raise handle_api_error(e)
                # Wait before retry (exponential backoff)
                await asyncio.sleep(2 ** attempt)


async def generate_image_request(
    prompt: str,
    model: str = "doubao-seedream-4-0-250828",
    size: str = "1024x1024",
    response_format: str = "b64_json",
    sequential_generation: bool = False
) -> Dict[str, Any]:
    """Make a request to generate an image.

    Args:
        prompt: Text prompt for image generation
        model: Model to use (default: doubao-seedream-4.0)
        size: Image size (e.g., "1024x1024", "2048x2048")
        response_format: Response format ("url" or "b64_json")
        sequential_generation: Whether to generate sequential images

    Returns:
        API response data
    """
    payload = {
        "model": model,
        "prompt": prompt,
        "size": size,
        "response_format": response_format
    }
    
    if sequential_generation:
        payload["sequential_image_generation"] = "auto"

    return await make_api_request(payload)


async def generate_sequence_request(
    prompt: str,
    max_images: int = 4,
    model: str = "doubao-seedream-4-0-250828",
    size: str = "1024x1024",
    response_format: str = "b64_json"
) -> Dict[str, Any]:
    """Make a request to generate a sequence of images.

    Args:
        prompt: Text prompt for image generation
        max_images: Maximum number of images to generate (1-15)
        model: Model to use (default: doubao-seedream-4.0)
        size: Image size (e.g., "1024x1024", "2048x2048")
        response_format: Response format ("url" or "b64_json")

    Returns:
        API response data
    """
    payload = {
        "model": model,
        "prompt": prompt,
        "size": size,
        "response_format": response_format,
        "sequential_image_generation": "auto"
    }

    return await make_api_request(payload)