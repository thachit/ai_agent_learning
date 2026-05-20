import mcp
from mcp.client.stdio import stdio_client
from mcp import StdioServerParameters
from agents import FunctionTool
import json
from pathlib import Path


account_server_file_path = str(Path.cwd().joinpath("week_6/lab_2/accounts_server.py"))

params = StdioServerParameters(command="uv", args=["run", account_server_file_path], env=None)


async def list_accounts_tools():
    async with stdio_client(params) as streams:
        async with mcp.ClientSession(*streams) as session:
            await session.initialize()
            tools_result = await session.list_tools()
            return tools_result.tools


async def call_accounts_tool(tool_name, tool_args):
    async with stdio_client(params) as streams:
        async with mcp.ClientSession(*streams) as session:
            await session.initialize()
            result = await session.call_tool(tool_name, tool_args)
            return result


async def read_accounts_resource(name):
    async with stdio_client(params) as streams:
        async with mcp.ClientSession(*streams) as session:
            await session.initialize()
            result = await session.read_resource(f"accounts://accounts_server/{name}")
            return result.contents[0].text


async def read_strategy_resource(name):
    async with stdio_client(params) as streams:
        async with mcp.ClientSession(*streams) as session:
            await session.initialize()
            result = await session.read_resource(f"accounts://strategy/{name}")
            return result.contents[0].text


async def get_accounts_tools_openai():
    print(f"\n ------> [accounts_client][get_accounts_tools_openai] START")
    openai_tools = []
    for tool in await list_accounts_tools():
        print(f"\n ------> [accounts_client][get_accounts_tools_openai] tool_name 0 = {tool.name}")
        schema = {**tool.inputSchema, "additionalProperties": False}

        def invoke_wrapper(ctx, args, toolname=tool.name):
            print(f"\n ------> [invoke_wrapper] tool_name 1 = {tool.name} - {toolname}")
            return call_accounts_tool(toolname, json.loads(args))

        openai_tool = FunctionTool(
            name=tool.name,
            description=tool.description,
            params_json_schema=schema,
            on_invoke_tool=invoke_wrapper

        )
        print(f"\n ++++++++++++++ [accounts_client][get_accounts_tools_openai] openai_tool = {openai_tool.name}")
        openai_tools.append(openai_tool)
    print(f"\n ------> [accounts_client][get_accounts_tools_openai] END with {len(openai_tools)} tools")
    return openai_tools