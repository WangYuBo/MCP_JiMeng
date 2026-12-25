"""Generate image sequence tool for Seedream MCP Server."""

import asyncio
from ..models import GenerateSequenceInput
from ..utils.api_client import generate_sequence_request
from ..utils.validators import validate_prompt, validate_size, validate_max_images, validate_model, validate_response_format
from ..utils.formatters import format_response
from ..utils.errors import SeedreamMCPError, ValidationError


async def generate_image_sequence(input: GenerateSequenceInput) -> str:
    """Generate sequential images from a single prompt using Seedream 4.0.

    Use this tool when you need to create multiple related images that form a sequence,
    such as story illustrations, process demonstrations, or evolutionary sequences.
    The AI will generate multiple images that are contextually related to each other.

    Args:
        prompt: Text description for sequential image generation (1-4000 chars)
        max_images: Maximum number of images in sequence (1-15)
        model: AI model to use (default: doubao-seedream-4-0-250828)
        size: Output image dimensions (1024x1024, 1024x1792, 1792x1024, 2048x2048)
        response_format: Return image URLs or base64 data
        format: Output format - "json" for structured data, "markdown" for readable text
        detail: Detail level - "concise" for summary, "detailed" for full information

    Returns:
        Formatted response containing generated image sequence

    Examples:
        generate_image_sequence(prompt="story of a robot exploring a forest", max_images=4)
        generate_image_sequence(prompt="evolution of a butterfly", format="markdown")
        generate_image_sequence(prompt="four seasons landscape", max_images=4, detail="detailed")

    Error Handling:
        - Invalid prompt: Provide descriptive text (1-4000 characters)
        - Invalid max_images: Must be between 1-15
        - Invalid size: Use supported dimensions (1024x1024, 1024x1792, 1792x1024, 2048x2048)
        - Rate limited: Wait before retry (see error message for duration)
        - Content policy: Modify prompt to avoid restricted content
        - Authentication: Check SEEDREAM_API_TOKEN environment variable
    """
    try:
        # Validate input parameters
        validate_prompt(input.prompt)
        validate_max_images(input.max_images)
        validate_size(input.size)
        validate_model(input.model)
        validate_response_format(input.response_format)

        # Make API request
        data = await generate_sequence_request(
            prompt=input.prompt,
            max_images=input.max_images,
            model=input.model,
            size=input.size,
            response_format=input.response_format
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
            message=f"Image sequence generation failed: {str(e)}",
            suggestion="Please check your input parameters and try again"
        )