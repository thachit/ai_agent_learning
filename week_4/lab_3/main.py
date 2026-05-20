import sys
from pathlib import Path

cwd = Path.cwd()
sys.path.insert(1, str(cwd))

import nest_asyncio
import asyncio
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages

from IPython.display import Image, display
import gradio as gr
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_community.tools.playwright.utils import create_async_playwright_browser
from langchain_community.agent_toolkits import PlayWrightBrowserToolkit
import requests

import os

from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import MemorySaver
from models_list import GPT_4o_MINI
from tools import all_tools

CHATBOT_NODE = "chatbot"
TOOL_NODE = "tools"

class State(TypedDict):
    messages: Annotated[list, add_messages]

graph_builder = StateGraph(State)

llm = ChatOpenAI(model=GPT_4o_MINI)
llm_with_tools = llm.bind_tools(all_tools)

async def chatbot(state: State):
    return {
        "messages": [llm_with_tools.invoke(state["messages"])]
    }

graph_builder.add_node(CHATBOT_NODE, chatbot)
graph_builder.add_node(TOOL_NODE, ToolNode(tools=all_tools))


graph_builder.add_conditional_edges(CHATBOT_NODE, tools_condition, TOOL_NODE)
graph_builder.add_edge(TOOL_NODE, CHATBOT_NODE)

graph_builder.add_edge(START, CHATBOT_NODE)

memory_saver = MemorySaver()
graph = graph_builder.compile(checkpointer=memory_saver)

# with open("graph.png", "wb") as f:
#     try:
#         f.write(graph.get_graph().draw_mermaid_png())
#     except ValueError as exc:
#         print(f"draw_mermaid_png error: {str(exc)}")

# print(graph.get_graph().draw_ascii())

config = {
    "configurable": {
        "thread_id": 11
    }
}

async def main():
    print("\nWhat do you want to search?\n")
    user_input = input("--> ")
    result = await graph.ainvoke({
        "messages": [{
            "role": "user", "content": user_input
        }]
    }, config=config)

    return result["messages"][-1].content

if __name__ == '__main__':
    nest_asyncio.apply()
    asyncio.run(main())

# async def chat(user_input: str, history):
#     result = await graph.ainvoke({
#         "messages": [{
#             "role": "user", "content": user_input
#         }]
#     }, config=config)
#
#     return result["messages"][-1].content
#
# gr.ChatInterface(chat).launch()

# please send me a push notification with a news headline from CNN

# please send me a push notification with top ten news headline from VNexpress

# please send me a push notification with top five news headline about ACB Stock including the Link