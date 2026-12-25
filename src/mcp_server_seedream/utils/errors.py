"""Error handling utilities for Seedream MCP Server."""

import httpx
from typing import Optional, Dict, Any


class SeedreamMCPError(Exception):
    """Base exception for Seedream MCP Server errors."""
    
    def __init__(
        self, 
        message: str, 
        suggestion: Optional[str] = None,
        error_code: Optional[str] = None
    ):
        self.message = message
        self.suggestion = suggestion
        self.error_code = error_code
        super().__init__(self.message)


class APIConnectionError(SeedreamMCPError):
    """Error when connection to Seedream API fails."""
    
    def __init__(self, original_error: Exception):
        super().__init__(
            message="Failed to connect to Seedream API",
            suggestion="Check your internet connection and try again",
            error_code="CONNECTION_ERROR"
        )
        self.original_error = original_error


class APIError(SeedreamMCPError):
    """Error when Seedream API returns an error response."""
    
    def __init__(self, status_code: int, error_message: str):
        super().__init__(
            message=f"Seedream API error (HTTP {status_code}): {error_message}",
            suggestion="Check your API key and request parameters",
            error_code=f"API_ERROR_{status_code}"
        )
        self.status_code = status_code


class ValidationError(SeedreamMCPError):
    """Error when input validation fails."""
    
    def __init__(self, field: str, reason: str):
        super().__init__(
            message=f"Validation error for '{field}': {reason}",
            suggestion="Check your input parameters and try again",
            error_code="VALIDATION_ERROR"
        )


class RateLimitError(SeedreamMCPError):
    """Error when rate limit is exceeded."""
    
    def __init__(self, retry_after: Optional[int] = None):
        message = "Rate limit exceeded for Seedream API"
        if retry_after:
            suggestion = f"Please wait {retry_after} seconds before retrying"
        else:
            suggestion = "Please wait a few minutes before retrying"
        
        super().__init__(
            message=message,
            suggestion=suggestion,
            error_code="RATE_LIMIT_ERROR"
        )


def handle_api_error(error: Exception) -> SeedreamMCPError:
    """Convert HTTP errors to appropriate SeedreamMCPError."""
    if isinstance(error, httpx.ConnectError):
        return APIConnectionError(error)
    elif isinstance(error, httpx.TimeoutException):
        return SeedreamMCPError(
            message="Request to Seedream API timed out",
            suggestion="Please try again later",
            error_code="TIMEOUT_ERROR"
        )
    elif isinstance(error, httpx.HTTPStatusError):
        status_code = error.response.status_code
        
        if status_code == 401:
            return SeedreamMCPError(
                message="Invalid API key",
                suggestion="Check your SEEDREAM_API_KEY environment variable",
                error_code="AUTH_ERROR"
            )
        elif status_code == 429:
            retry_after = error.response.headers.get("Retry-After")
            retry_seconds = int(retry_after) if retry_after else None
            return RateLimitError(retry_seconds)
        elif 400 <= status_code < 500:
            try:
                error_data = error.response.json()
                error_msg = error_data.get("error", {}).get("message", str(error))
            except Exception:
                error_msg = str(error)
            
            return APIError(status_code, error_msg)
        else:
            return APIError(status_code, str(error))
    else:
        return SeedreamMCPError(
            message=f"Unexpected error: {str(error)}",
            suggestion="Please report this error if it persists",
            error_code="UNKNOWN_ERROR"
        )