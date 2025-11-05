"""
MCP Server for Seedream API

A Model Context Protocol server for interacting with Seedream API to generate images.
"""

__version__ = "0.1.0"
__author__ = "MCP Seedream Team"

# 导出主要的模块
from .server import mcp

__all__ = ["mcp"]