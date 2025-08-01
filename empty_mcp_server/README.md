# empty_mcp_server

A minimal, no‑tools MCP server skeleton that complies with the
Model Context Protocol (MCP). It exposes no prompts, tools or resources
— perfect as a clean starting point.

## Quick start

```bash
# Create & activate virtual environment as you prefer, then:
pip install "mcp[cli]"
python -m empty_mcp_server.server
```

## Development

Use `uv`, `pip`, or `hatch` workflows. The server communicates over
stdin/stdout, so it can be embedded in editors like Cursor AI.
