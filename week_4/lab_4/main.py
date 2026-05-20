import asyncio
import sys
from pathlib import Path

import nest_asyncio

cwd = Path.cwd()
sys.path.insert(1, str(cwd))

from typing import Annotated, TypedDict, List, Dict, Any, Optional
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

from langchain_openai import ChatOpenAI
from langchain_community.agent_toolkits import PlayWrightBrowserToolkit
from langchain_community.tools.playwright.utils import create_async_playwright_browser

from langgraph.graph import START, END, StateGraph
from langgraph.checkpoint.memory import MemorySaver

from langgraph.prebuilt import ToolNode
from langgraph.graph.message import add_messages

from pydantic import BaseModel, Field
from IPython.display import Image, display
import gradio as gr
import uuid

from models_list import GPT_4o_MINI
from utils import format_conversation

WORKER_NODE = "worker"
EVALUATOR_NODE = "evaluator"
TOOLS_NODE = "tools"


class EvaluatorOutput(BaseModel):
    feedback: str = Field(description="Feedback on the assistant's response")
    success_criteria_met: bool = Field(description="Whether the success criteria have been met")
    user_input_needed: bool = Field(description="True if more input is needed from the user, or clarifications, or the assistant is stuck")

class State(TypedDict):
    messages: Annotated[List[Any], add_messages]
    success_criteria: str
    feedback_on_work: Optional[str]
    success_criteria_met: bool
    user_input_needed: bool

# Get our async Playwright tools
# If you get a NotImplementedError here or later, see the Heads Up at the top of the 3_lab3 notebook


async_browser = create_async_playwright_browser(headless=False)
toolkit = PlayWrightBrowserToolkit.from_browser(async_browser=async_browser)
tools = toolkit.get_tools()

# for tool in tools:
#     print(f"\n---> Tool {tool.name}={tool}")

# Initialize the LLMs
worker_llm = ChatOpenAI(model=GPT_4o_MINI)
worker_llm_with_tools = worker_llm.bind_tools(tools)

evaluator_llm = ChatOpenAI(model=GPT_4o_MINI)
evaluator_llm_with_tools = evaluator_llm.with_structured_output(EvaluatorOutput)

def worker(state: State) -> Dict[str, Any]:
    system_message = f"""You are a helpful assistant that can use tools to complete tasks.
    You keep working on a task until either you have a question or clarification for the user, or the success criteria is met.
    This is the success criteria:
    {state['success_criteria']}
    You should reply either with a question for the user about this assignment, or with your final response.
    If you have a question for the user, you need to reply by clearly stating your question. An example might be:

    Question: please clarify whether you want a summary or a detailed answer

    If you've finished, reply with the final answer, and don't ask a question; simply reply with the answer.
    """

    if state.get("feedback_on_work"):
        system_message += f"""
        Previously you thought you completed the assignment, but your reply was rejected because the success criteria was not met.
        Here is the feedback on why this was rejected:
        {state['feedback_on_work']}
        With this feedback, please continue the assignment, ensuring that you meet the success criteria or have a question for the user."""

    print("\n\n=====================================================================")
    print(f"\n\n[{WORKER_NODE}] system_message = {system_message}" )

    # Add in the system message
    found_system_message = False
    messages = state["messages"]

    for message in messages:
        if isinstance(message, SystemMessage):
            message.content = system_message
            found_system_message = True

    if not found_system_message:
        messages = [SystemMessage(content=system_message)] + messages

    # Invoke the LLM with tools
    response = worker_llm_with_tools.invoke(messages)

    # Return update state
    print(f"\n\n[{WORKER_NODE}] response = {response}")
    return {
        "messages": [response]
    }

def worker_router(state: State) -> str:
    last_message = state["messages"][-1]

    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        print(f"\n\n[worker_router] return tools")
        return "tools"
    else:
        print(f"\n\n[worker_router] return evaluator")
        return "evaluator"

def evaluator(state: State) -> State:
    last_response = state['messages'][-1].content

    system_message = """You are an evaluator that determines if a task has been completed successfully by an Assistant.
    Assess the Assistant's last response based on the given criteria. Respond with your feedback, and with your decision on whether the success criteria has been met,
    and whether more input is needed from the user."""

    user_message = f"""You are evaluating a conversation between the User and Assistant. You decide what action to take based on the last response from the Assistant.
    The entire conversation with the assistant, with the user's original request and all replies, is:
    {format_conversation(state['messages'])}
    The success criteria for this assignment is:
    {state['success_criteria']}
    And the final response from the Assistant that you are evaluating is:
    {last_response}
    Respond with your feedback, and decide if the success criteria is met by this response.
    Also, decide if more user input is required, either because the assistant has a question, needs clarification, or seems to be stuck and unable to answer without help.
    """

    print(f"\n\n[{EVALUATOR_NODE}] user_message = {user_message}")

    if state['feedback_on_work']:
        user_message += f"Also, note that in a prior attempt from the Assistant, you provided this feedback: {state['feedback_on_work']}\n"
        user_message += "If you're seeing the Assistant repeating the same mistakes, then consider responding that user input is required."

    evaluator_messages = [SystemMessage(content=system_message), HumanMessage(content=user_message)]

    eval_result = evaluator_llm_with_tools.invoke(evaluator_messages)
    print(f"\n\n[{EVALUATOR_NODE}] eval_result = {eval_result}")
    new_state = {
        "messages": [{
            "role": "assistant",
            "content": f"Evaluator Feedback on this answer: {eval_result.feedback}"
        }],
        "feedback_on_work": eval_result.feedback,
        "success_criteria_met": eval_result.success_criteria_met,
        "user_input_needed": eval_result.user_input_needed
    }

    return new_state

def route_based_on_evaluation(state: State) -> str:
    if state["success_criteria_met"] or state["user_input_needed"]:
        print(f"\n\n[route_based_on_evaluation] return END")
        return "END"
    else:
        print(f"\n\n[route_based_on_evaluation] return worker")
        return "worker"

graph_builder = StateGraph(State)

# Add nodes
graph_builder.add_node(WORKER_NODE, worker)
graph_builder.add_node(TOOLS_NODE, ToolNode(tools=tools))
graph_builder.add_node(EVALUATOR_NODE, evaluator)

# Add edges
graph_builder.add_edge(START, WORKER_NODE)
graph_builder.add_conditional_edges(WORKER_NODE, worker_router, {"tools": TOOLS_NODE, "evaluator": EVALUATOR_NODE})
graph_builder.add_edge(TOOLS_NODE, WORKER_NODE)
graph_builder.add_conditional_edges(EVALUATOR_NODE, route_based_on_evaluation, {"worker": WORKER_NODE, "END": END})

# Compile the Graph
memory = MemorySaver()
graph = graph_builder.compile(checkpointer=memory)

# with open("week_4/lab_4/graph.png", "wb") as f:
#     try:
#         f.write(graph.get_graph().draw_mermaid_png())
#     except ValueError as exc:
#         print(f"draw_mermaid_png error: {str(exc)}")

def make_thread_id() -> str:
    return str(uuid.uuid4())

async def process_message(message, success_criteria, history, thread):
    config = {
        "configurable": {
            "thread_id": thread
        }
    }

    state = {
        "messages": message,
        "success_criteria": success_criteria,
        "feedback_on_work": None,
        "success_criteria_met": False,
        "user_input_needed": False
    }

    result = await graph.ainvoke(state, config=config)
    user = {"role": "user", "content": message}
    reply = {"role": "assistant", "content": result["messages"][-2].content}
    feedback = {"role": "assistant", "content": result["messages"][-1].content}

    print(f"[process_message] history = {history}")
    print(f"[process_message] user = {user}")
    print(f"[process_message] reply = {reply}")
    print(f"[process_message] feedback = {feedback}")
    return history + [user, reply, feedback]

async def reset():
    return "", "", None, make_thread_id()

async def main():
    print("\n\nYour request to your sidekick:")
    message = input("--> ")
    print("\n\nWhat are your success critiera?")
    success_criteria = input("--> ")
    history = []
    history = await process_message(message, success_criteria, history, make_thread_id())
    print(f"\n\n\nFinal result = {history}")

if __name__ == '__main__':
    nest_asyncio.apply()
    asyncio.run(main())

# what is the current SGD/VND exchange rate?
# An accurate answer