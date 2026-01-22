#!/usr/bin/env python3
"""Simple test script to verify MCP server functionality."""
import os
import sys
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

os.environ["NEO4J_DEMO_MODE"] = "true"

async def test_server():
    """Test the MCP server."""
    # Create server parameters
    server_params = StdioServerParameters(
        command="/app/auto-mcp-upload/.venv/bin/neo4j-mcp-server",
        args=[],
        env={"NEO4J_DEMO_MODE": "true"}
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Initialize
            await session.initialize()

            # List tools
            result = await session.list_tools()
            print(f"✅ Found {len(result.tools)} tools:")
            for tool in result.tools:
                print(f"  - {tool.name}: {tool.description}")

            return len(result.tools)

if __name__ == "__main__":
    count = asyncio.run(test_server())
    print(f"\n✅ Test passed! Server has {count} tools available.")
    sys.exit(0)