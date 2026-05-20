import sys
from pathlib import Path

cwd = Path.cwd()
sys.path.insert(1, str(cwd))

import asyncio
from agents import Agent, Runner, trace
from agents.mcp import MCPServerStdio, MCPServerSse

from accounts_client import get_accounts_tools_openai, read_accounts_resource, list_accounts_tools

from models_list import GPT_4o_MINI

params = {
    "command": "uv",
    "args": ["run", "/Users/thachnguyen/Programming/Python/first_ai_agent/week_6/lab_2/accounts_server.py"]
}

# instructions = "You are able to manage an account for a client, and answer questions about the account."

instructions = """
You are able to manage an account for a client, and answer questions about the account.
You ALREADY HAVE direct access to the client's internal account database through your connected tools and resources. 
Rule 1: You MUST completely trust the tools and resources provided to you.
Rule 2: You MUST actively fetch data from your resources/tools when asked about account balances, holdings, or information. 
Rule 3: NEVER say you do not have access. If a user asks for their info, immediately call the tool/resource to retrieve it.
"""

request = "My name is Ed and my account is under the name Ed. What's my balance and my holdings?"
model = GPT_4o_MINI

agent_name = "account_manager"

async def main():
    # mcp_tools = await list_accounts_tools()
    # print(mcp_tools)
    print("\n******* [main.py] START LIST TOOL")
    openai_tools = await get_accounts_tools_openai()
    print("\n******* [main.py] END LIST TOOL")

    print("\n******* [main.py] START TO CREATE NEW AGENT")
    agent = Agent(
        name=agent_name,
        instructions=instructions,
        model=model,
        tools=openai_tools
    )
    print("\n******* [main.py] FINISH TO CREATE NEW AGENT")

    for openai_tool in openai_tools:
        print(openai_tool.name, openai_tool.on_invoke_tool)

    with trace(agent_name):
        print("\n******* [main.py] START TO RUN AGENT")
        result = await Runner.run(agent, request)
        print("\n\n=========================================")
        print(result.final_output)
        print("\n******* [main.py] FINISH TO RUN AGENT")

    context = await read_accounts_resource("Ed")
    print(f"\nAccount resource = {context}")
    print("\n******* [main.py] END")

if __name__ == '__main__':
    asyncio.run(main())