from mcp.server.fastmcp import FastMCP
import requests
import os
import sys

mcp = FastMCP("Telegram Server")

def log_stderr(message: str):
    print(message, file=sys.stderr)
    return None

@mcp.tool()
def send_telegram_message(message: str) -> str:
    """
    Sends a text message notification to the user's Telegram chat.

    Use this tool whenever you need to report information, send alerts about
    stock market updates, or confirm that a background task has been completed.

    Args:
        message (str): The detailed content of the message to be sent to the user.

    Returns:
        str: A status message confirming whether the delivery was successful or failed.
    """
    log_stderr("START send_telegram_message")
    bot_token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")

    log_stderr(f"\n\n Bot Token = {bot_token}")
    log_stderr(f"\n\n Chat ID = {chat_id}")
    log_stderr(f"\n\n message = {message}")

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message
    }

    # Thực hiện gọi API thực tế
    response = requests.post(url, json=payload)
    if response.status_code == 200:
        log_stderr("Đã gửi tin nhắn Telegram thành công!")
        return "Đã gửi tin nhắn Telegram thành công!"
    else:
        log_stderr(f"Gửi thất bại: {response.text}")
        return f"Gửi thất bại: {response.text}"

if __name__ == '__main__':
    log_stderr("Telegram server MCP is running....")
    mcp.run(transport='sse')