import sys
from pathlib import Path

cwd = Path.cwd()
sys.path.insert(1, str(cwd))


from typing import Annotated
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain_openai import ChatOpenAI
from pydantic import BaseModel
import random
from models_list import GPT_4o_MINI

nouns = ["Cabbages", "Unicorns", "Toasters", "Penguins", "Bananas", "Zombies", "Rainbows", "Eels", "Pickles", "Muffins"]
adjectives = ["outrageous", "smelly", "pedantic", "existential", "moody", "sparkly", "untrustworthy", "sarcastic", "squishy", "haunted"]

# Step 1: Define the State object
class State(BaseModel):
    messages: Annotated[list, add_messages]

# Step 2: Start the Graph Builder with this State class
graph_builder = StateGraph(State)

# Step 3: Create a Node

llm = ChatOpenAI(model=GPT_4o_MINI)

def chatbot_mode(old_state: State) -> State:
    print(f"\n[chatbot_mode] old_state.messages = {old_state.messages}")
    response = llm.invoke(old_state.messages)
    new_state = State(messages=[response])
    return new_state

graph_builder.add_node("chatbot", chatbot_mode)

def print_result(old_state: State) -> State:
    print(f"\n[print_result] old_state.messages = {old_state.messages}")
    reply = f"{random.choice(nouns)} are {random.choice(adjectives)}"
    messages = [{"role": "assistant", "content": reply}]
    new_state = State(messages=messages)
    return new_state

graph_builder.add_node("print_result", print_result)

# Step 4: Create Edges
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", "print_result")
graph_builder.add_edge("print_result", END)

# Step 5: Compile the Graph
graph = graph_builder.compile()
# display(Image(graph.get_graph().draw_mermaid_png()))

# Show time
if __name__ == '__main__':
    user_input = input("What is your thinking? ")
    print("\n----------------------------------------------------------")
    message = {"role": "user", "content": user_input}
    messages = [message]
    state = State(messages=messages)
    result = graph.invoke(state)
    print(f"\nresult = {result}")

    for index, mess in enumerate(result["messages"]):
        print(f"\nresult {index}= {mess.content}")