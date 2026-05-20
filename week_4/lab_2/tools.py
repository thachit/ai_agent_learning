from langchain_core.tools import Tool
from langchain_community.utilities import GoogleSerperAPIWrapper

serper = GoogleSerperAPIWrapper()

def search(message: str):
    """Useful for when you need more information from an online search"""
    print(f"[search] message = {message}")
    return serper.run(message)

def push(text: str):
    """Send a push notification to the user"""
    print("[PUSH] Notification was sent!!!")

tool_search = Tool(
    name="search",
    func=search,
    description="Useful for when you need more information from an online search"
)

tool_push = Tool(
    name="send_push_notification",
    func=push,
    description="useful for when you want to send a push notification"
)

tools = [tool_search, tool_push]