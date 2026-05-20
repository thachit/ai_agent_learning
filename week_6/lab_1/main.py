import asyncio
import sys
from pathlib import Path

cwd = Path.cwd()
sys.path.insert(1, str(cwd))

import os
import asyncio
from openai import AsyncOpenAI
from agents import Agent, Runner, trace, OpenAIChatCompletionsModel
from agents.mcp import MCPServerStdio, MCPServerSse
from models_list import GPT_4o_MINI, GPT_5_5, CLAUDE_SONNET4_5, LLAMA_3_2, GEMINI_2_5_FLASH, GEMINI_3_1_PRO, GEMINI_2_5_PRO

CHOICE_MODELS = GPT_4o_MINI

fetch_params = {"command": "uvx", "args": ["mcp-server-fetch"]}

playwright_params = {"command": "npx","args": [ "@playwright/mcp@latest"]}

sandbox_path = os.path.abspath(os.path.join(os.getcwd(), "week_6/sandbox"))

print(f"\n\n sandbox_path  = {sandbox_path}\n\n")
files_params = {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem", sandbox_path]}

# ====================================================
# Telegram MCP

# 1. Khai báo Token bảo mật
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")
# 2. Khai báo params cho Telegram MCP Server
# telegram_params = {
#     "command": sys.executable, # Dùng luôn trình thông dịch Python đang chạy
#     "args": ["/Users/thachnguyen/Programming/Python/first_ai_agent/week_6/lab_1/telegram_server.py"], # Trỏ tới file server cục bộ của bạn
#     "env": {
#         "TELEGRAM_BOT_TOKEN": str(TELEGRAM_BOT_TOKEN).strip(),
#         "TELEGRAM_CHAT_ID": str(TELEGRAM_CHAT_ID).strip()
#     }
# }

telegram_sse_params = {
    "url": "http://127.0.0.1:8000/sse"
}
# ====================================================

instructions = """
    You browse the internet to accomplish your instructions.
    You are highly capable at browsing the internet independently to accomplish your task, 
    including accepting all cookies and clicking 'not now' as
    appropriate to get to the content you need. If one website isn't fruitful, try another. 
    Be persistent until you have solved your assignment,
    trying different options and sites as needed.
    When you need to write files, you do that inside the sandbox folder only.
    And when you need to send messages, you do that by using mcp telegram
"""

async def main():
    topic = "IT Job Market"
    language = "Vietnamese"
    async with MCPServerStdio(params=files_params, client_session_timeout_seconds=60) as mcp_server_files:
        async with MCPServerStdio(params=fetch_params, client_session_timeout_seconds=60) as mcp_server_browser:
            async with MCPServerSse(params=telegram_sse_params, client_session_timeout_seconds=60) as mcp_telegram:
                list_tools = await mcp_telegram.list_tools()
                # print(list_tools)
                agent = Agent(
                    name="investigator",
                    instructions=instructions,
                    model=CHOICE_MODELS,
                    mcp_servers=[mcp_server_files, mcp_server_browser, mcp_telegram]
                )

                with trace("investigate"):
                    result = await Runner.run(
                        agent,
                        f"Find the top 5 latest news stories about {topic}, then summarize it in {language}, each summary should be include the link to read the full story. Finally, use your Telegram tool to send a summary message.",
                        max_turns=10
                    )
                    print(result.final_output)

if __name__ == '__main__':
    asyncio.run(main())

# Find a great recipe for Banoffee Pie, then summarize it in markdown to banoffee.md
# Find the top 10 latest news stories about the US-Iran war, then summarize it in markdown to banoffee.md
# Find the top 10 latest update on https://huggingface.co/, then summarize it in markdown to huggingface.md

# Find the best model for Stock Trading on https://huggingface.co/, then summarize it in markdown to trading_model.md

# Find the top 10 latest news stories about AI, then summarize it in Vietnamese and use your Telegram tool to send a summary message.

# Find the top 10 latest news stories about Software development, then summarize it in Vietnamese and use your Telegram tool to send a summary message.