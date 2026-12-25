"""Input validation utilities for Seedream MCP Server."""

import re
from typing import Optional
from .errors import ValidationError


VALID_SIZES = {
    "1024x1024",
    "1024x1792", 
    "1792x1024",
    "2048x2048"
}


def validate_prompt(prompt: str) -> None:
    """Validate prompt parameter.

    Args:
        prompt: Text prompt to validate

    Raises:
        ValidationError: If prompt is invalid
    """
    if not prompt or not prompt.strip():
        raise ValidationError("prompt", "Prompt cannot be empty")
    
    if len(prompt.strip()) > 4000:
        raise ValidationError("prompt", "Prompt exceeds maximum length of 4000 characters")


def validate_size(size: str) -> None:
    """Validate image size parameter.

    Args:
        size: Image size to validate

    Raises:
        ValidationError: If size is invalid
    """
    if size not in VALID_SIZES:
        valid_sizes = ", ".join(sorted(VALID_SIZES))
        raise ValidationError(
            "size", 
            f"Invalid image size. Must be one of: {valid_sizes}"
        )


def validate_max_images(max_images: int) -> None:
    """Validate maximum images parameter.

    Args:
        max_images: Maximum number of images to validate

    Raises:
        ValidationError: If max_images is invalid
    """
    if max_images < 1:
        raise ValidationError("max_images", "Must generate at least 1 image")
    
    if max_images > 15:
        raise ValidationError("max_images", "Cannot generate more than 15 images in sequence")


def validate_model(model: str) -> None:
    """Validate model parameter.

    Args:
        model: Model name to validate

    Raises:
        ValidationError: If model is invalid
    """
    if not model:
        raise ValidationError("model", "Model cannot be empty")
    
    # Check if model follows expected pattern
    if not re.match(r"^[a-zA-Z0-9-_.]+$", model):
        raise ValidationError("model", "Model name contains invalid characters")


def validate_response_format(response_format: str) -> None:
    """Validate response format parameter.

    Args:
        response_format: Response format to validate

    Raises:
        ValidationError: If response_format is invalid
    """
    valid_formats = {"url", "b64_json"}
    if response_format not in valid_formats:
        raise ValidationError(
            "response_format",
            f"Invalid response format. Must be one of: {', '.join(sorted(valid_formats))}"
        )