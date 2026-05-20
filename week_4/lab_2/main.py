import sys
from pathlib import Path

cwd = Path.cwd()
sys.path.insert(1, str(cwd))

import sqlite3
import gradio as gr
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
from langgraph.checkpoint.sqlite import SqliteSaver
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import ToolNode, tools_condition
from models_list import GPT_4o_MINI

db_path = "memory.db"
conn = sqlite3.connect(db_path, check_same_thread=False)
sql_memory = SqliteSaver(conn)

from tools import tools

# Step 1: Define State object
class State(TypedDict):
    messages: Annotated[list, add_messages]

# Step 2: Start the Graph Builder with the State class
graph_builder = StateGraph(State)

# This is difference
llm = ChatOpenAI(model=GPT_4o_MINI)
llm_with_tools = llm.bind_tools(tools)

# Step 3: Create Node
def chatbot(state: State):
    messages = [llm_with_tools.invoke(state["messages"])]
    print(f"\n\n[chatbox] message = {messages}")
    print("\n\n")
    return {
        "messages": messages
    }

def end(state: State):
    print(f"\n\nend function")

graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("tools", ToolNode(tools=tools))
graph_builder.add_node("end", end)


# Step 4: Create Edges
graph_builder.add_conditional_edges(
    "chatbot",
    tools_condition,
    {
        "tools": "tools",
        END: "end"
    }
)

# Anytime this tool is called, we return the chatbot to decide the next step
graph_builder.add_edge("tools", "chatbot")
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("end", END)

# Step 5: Compile the Graph
graph = graph_builder.compile(checkpointer=sql_memory)
print(graph.get_graph().draw_ascii())

with open("graph.png", "wb") as f:
    try:
        f.write(graph.get_graph().draw_mermaid_png())
    except ValueError as exc:
        print(f"draw_mermaid_png error: {str(exc)}")

config = {"configurable": {"thread_id": "1"}}
def chat(user_input: str, history):
    result = graph.invoke({
        "messages": [{
            "role": "user",
            "content": user_input
        }]
    }, config=config)

    return result["messages"][-1].content

gr.ChatInterface(chat).launch()

graph.get_state(config)

# Most recent first

list(graph.get_state_history(config))

# please send me a push notification with the current US dollar to VND