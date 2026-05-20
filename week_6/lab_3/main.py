import sys
import os
from pathlib import Path
from datetime import datetime

from agents import Agent, trace, Runner

sys.path.insert(1, str(Path.cwd()))

import asyncio
from agents.mcp import MCPServerStdio

from models_list import GPT_4o_MINI

instructions = "You are able to search the web for information and briefly summarize the takeaways."
request = f"Please research the latest news on MB Securities Joint Stock Company stock price and briefly summarize its outlook. \
For context, the current date is {datetime.now().strftime('%Y-%m-%d')}"

model = GPT_4o_MINI

params = {
    "command": "npx",
    "args": ["-y", "mcp-memory-libsql"],
    "env": {
        "LIBSQL_URL": "file:./memory/ed.db"
    }
}

mcp_search_params = {
    "command": "npx",
    "args": ["-y", "@modelcontextprotocol/server-brave-search"],
    "env": {
        "BRAVE_API_KEY": os.getenv("BRAVE_API_KEY")
    }
}

async def main():
    async with MCPServerStdio(params=mcp_search_params, client_session_timeout_seconds=30) as mcp_server:
        mcp_tools = await mcp_server.list_tools()

        # for mcp_tool in mcp_tools:
        #     print(f"\n {mcp_tool}")

        agent = Agent(
            name="agent",
            instructions=instructions,
            model=model,
            mcp_servers=[mcp_server]
        )

        with trace("conversation"):
            result = await Runner.run(agent, request)
            print("########################################################################")
            print(result.final_output)

if __name__ == '__main__':
    asyncio.run(main())