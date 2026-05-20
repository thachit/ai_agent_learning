from langchain_core.tools import Tool
from langchain_community.agent_toolkits import PlayWrightBrowserToolkit
from langchain_community.tools.playwright.utils import create_async_playwright_browser


def push(text: str):
    """Send a push notification to the user"""
    print(f"\n[Push tool]Message was sent: {text}!!!!")

tool_push = Tool(
    name="send_push_notification",
    func=push,
    description="useful for when you want to send a push notification"
)

async_browser =  create_async_playwright_browser(headless=False)  # headful mode
toolkit = PlayWrightBrowserToolkit.from_browser(async_browser=async_browser)
tools = toolkit.get_tools()

all_tools = tools + [tool_push]

for tool in all_tools:
    print(f"\n---> Tool {tool.name}={tool}")