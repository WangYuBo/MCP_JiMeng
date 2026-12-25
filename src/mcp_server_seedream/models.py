"""Data models for Seedream MCP Server."""

from pydantic import BaseModel, Field
from typing import Literal, Optional


class GenerateImageInput(BaseModel):
    """Input model for generate_image tool."""
    model_config = {"extra": "forbid"}

    prompt: str = Field(
        description="Text prompt for image generation. Examples: 'a cat sitting on a bookshelf', 'futuristic cityscape at sunset'",
        min_length=1,
        max_length=4000,
        examples=["a beautiful sunset over mountains", "cute cartoon character"]
    )

    model: str = Field(
        default="doubao-seedream-4-0-250828",
        description="Model to use for generation. Default: doubao-seedream-4-0-250828",
        examples=["doubao-seedream-4-0-250828"]
    )

    size: str = Field(
        default="1024x1024",
        description="Image size. Options: 1024x1024, 1024x1792, 1792x1024, 2048x2048",
        examples=["1024x1024", "1024x1792"]
    )

    response_format: Literal["url", "b64_json"] = Field(
        default="url",
        description="Response format. 'url' for image URLs, 'b64_json' for base64 encoded images",
        examples=["url", "b64_json"]
    )

    sequential_generation: bool = Field(
        default=False,
        description="Whether to generate sequential images. If True, may generate multiple images based on prompt",
        examples=[True, False]
    )

    format: Literal["json", "markdown"] = Field(
        default="json",
        description="Output format. 'json' for structured data, 'markdown' for readable text",
        examples=["json", "markdown"]
    )

    detail: Literal["concise", "detailed"] = Field(
        default="concise",
        description="Detail level. 'concise' returns summary, 'detailed' returns full information",
        examples=["concise", "detailed"]
    )


class GenerateSequenceInput(BaseModel):
    """Input model for generate_image_sequence tool."""
    model_config = {"extra": "forbid"}

    prompt: str = Field(
        description="Text prompt for sequential image generation. Examples: 'story of a robot exploring a forest', 'evolution of a butterfly'",
        min_length=1,
        max_length=4000,
        examples=["a day in the life of a cat", "four seasons landscape"]
    )

    max_images: int = Field(
        default=4,
        description="Maximum number of images to generate in sequence (1-15)",
        ge=1,
        le=15,
        examples=[4, 8, 12]
    )

    model: str = Field(
        default="doubao-seedream-4-0-250828",
        description="Model to use for generation. Default: doubao-seedream-4-0-250828",
        examples=["doubao-seedream-4-0-250828"]
    )

    size: str = Field(
        default="1024x1024",
        description="Image size. Options: 1024x1024, 1024x1792, 1792x1024, 2048x2048",
        examples=["1024x1024", "1024x1792"]
    )

    response_format: Literal["url", "b64_json"] = Field(
        default="url",
        description="Response format. 'url' for image URLs, 'b64_json' for base64 encoded images",
        examples=["url", "b64_json"]
    )

    format: Literal["json", "markdown"] = Field(
        default="json",
        description="Output format. 'json' for structured data, 'markdown' for readable text",
        examples=["json", "markdown"]
    )

    detail: Literal["concise", "detailed"] = Field(
        default="concise",
        description="Detail level. 'concise' returns summary, 'detailed' returns full information",
        examples=["concise", "detailed"]
    )