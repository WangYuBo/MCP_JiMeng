"""Generate image tool for Seedream MCP Server."""

from ..models import GenerateImageInput
from ..utils.api_client import generate_image_request
from ..utils.formatters import format_response
from ..utils.validators import (
    validate_prompt, validate_size, validate_model, validate_response_format
)
from ..utils.errors import ValidationError, SeedreamMCPError


async def generate_image(input: GenerateImageInput) -> str:
    """Generate images from text prompts using Seedream 4.0.

    Use this tool when you need to create visual content from text descriptions.
    Perfect for generating artwork, illustrations, concept designs, or any visual
    representation based on textual input.

    Args:
        prompt: Text description of desired image (1-4000 chars)
        model: AI model to use (default: doubao-seedream-4-0-250828)
        size: Output image dimensions (1024x1024, 1024x1792, 1792x1024, 2048x2048)
        response_format: Return image URLs or base64 data
        sequential_generation: Enable sequential image generation
        format: Output format - "json" for structured data, "markdown" for readable text
        detail: Detail level - "concise" for summary, "detailed" for full information

    Returns:
        Formatted response containing generated image(s)

    Examples:
        generate_image(prompt="a majestic dragon flying over mountains", size="1024x1024")
        generate_image(prompt="cyberpunk city at night", format="markdown", detail="detailed")
        generate_image(prompt="cute cat illustration", response_format="b64_json")

    Error Handling:
        - Invalid prompt: Provide descriptive text (1-4000 characters)
        - Invalid size: Use supported dimensions (1024x1024, 1024x1792, 1792x1024, 2048x2048)
        - Rate limited: Wait before retry (see error message for duration)
        - Content policy: Modify prompt to avoid restricted content
        - Authentication: Check SEEDREAM_API_TOKEN environment variable
    """
    try:
        # Validate input parameters
        validate_prompt(input.prompt)
        validate_size(input.size)
        validate_model(input.model)
        validate_response_format(input.response_format)

        # Make API request
        data = await generate_image_request(
            prompt=input.prompt,
            model=input.model,
            size=input.size,
            response_format=input.response_format,
            sequential_generation=input.sequential_generation
        )

        # Format response
        response = format_response(
            data,
            format=input.format,
            detail=input.detail
        )

        return response

    except ValidationError:
        # Validation errors already have actionable suggestions
        raise
    except Exception as e:
        # Convert other exceptions to SeedreamMCPError
        raise SeedreamMCPError(
            message=f"Image generation failed: {str(e)}",
            suggestion="Please check your input parameters and try again"
        )