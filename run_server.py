#!/usr/bin/env python3
"""Entry point script for Seedream MCP Server."""

import sys
import os

# Add the src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from mcp_server_seedream.server import mcp

if __name__ == "__main__":
    mcp.run()