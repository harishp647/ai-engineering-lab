import argparse
import asyncio
import sys
import os
from pathlib import Path
from datetime import timedelta
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def run(tool=None, prompt=None):
    params = StdioServerParameters(command=sys.executable,
        args=[str(Path(__file__).with_name("server.py"))],
        env={**os.environ})
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write, read_timeout_seconds=timedelta(seconds=220)) as session:
            await session.initialize()
            result = await session.list_tools()
            print("Discovered tools:")
            for item in result.tools:
                print(item.name, item.description, item.inputSchema)
            if tool:
                if tool not in {item.name for item in result.tools}:
                    raise ValueError("Tool not discovered")
                args = {"prompt": prompt} if tool == "generate_text" else {}
                result = await session.call_tool(tool, arguments=args)
                print(result.model_dump_json(indent=2))
                if result.isError:
                    return 1
    return 0

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--tool", choices=["get_system_info", "get_llm_health", "generate_text"])
    parser.add_argument("--prompt")
    args = parser.parse_args()
    if args.tool == "generate_text" and not args.prompt:
        parser.error("--prompt required for generate_text")
    sys.exit(asyncio.run(run(args.tool, args.prompt)))
