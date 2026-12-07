#!/usr/bin/env python3
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("my-skill")

@mcp.tool()
def example(input: str) -> str:
    """Describe what this tool does."""
    return f"Result: {input}"

if __name__ == "__main__":
    mcp.run()
