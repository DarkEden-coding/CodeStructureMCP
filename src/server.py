"""Entry point for the MCP server."""

import asyncio
import sys
from pathlib import Path

# Add project root to path (parent of src)
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.mcp_impl.server import main as mcp_main

if __name__ == "__main__":
    asyncio.run(mcp_main())
