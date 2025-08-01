"""
A do‑nothing MCP server that satisfies the protocol handshake.

Run with:
  python -m empty_mcp_server.server
"""

import asyncio

import mcp.server.stdio
from mcp.server.lowlevel import NotificationOptions, Server
from mcp.server.models import InitializationOptions

# 2‑space indentation everywhere ↓
server = Server("empty-example")


async def run() -> None:
  """Start the server over stdio."""
  async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
    await server.run(
      read_stream,
      write_stream,
      InitializationOptions(
        server_name="empty-example",
        server_version="0.1.0",
        capabilities=server.get_capabilities(
          notification_options=NotificationOptions(),
          experimental_capabilities={},
        ),
      ),
    )


if __name__ == "__main__":
  asyncio.run(run())
