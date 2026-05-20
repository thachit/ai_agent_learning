from agents import Agent, Runner, trace
from agents.agent import StopAtTools
import asyncio

from models_list import GPT_4o_MINI
from week_2.lab_3.tools import send_email, tool_1, tool_2, tool_3, subject_tool, html_tool
from week_2.lab_3.guard_rails import guardrail_against_name

EMAIL_LANGUAGE = "English"
USERNAME = ""

from week_2.lab_3.lab_3_instructions import (
    sale_manager_instructions as instructions,
    email_manager_instructions
)

emailer_agent = Agent(
    name="Email Manager",
    instructions=email_manager_instructions,
    tools=[subject_tool, html_tool, send_email],
    model=GPT_4o_MINI,
    handoff_description="Convert an email to HTML and send it"
)

sale_manager = Agent(
    name="Sales Manager",
    instructions=instructions,
    tools=[tool_3, tool_1, tool_2],
    model=GPT_4o_MINI,
    handoffs=[emailer_agent],
    input_guardrails=[guardrail_against_name],
    tool_use_behavior=StopAtTools(stop_at_tool_names=["Busy Sales Agent (llama3.2)"])
)

async def sale_manager_action():
    if USERNAME:
        message = f"Send a cold sales email in {EMAIL_LANGUAGE} addressed to 'Dear CEO' from {USERNAME}"
    else:
        message = f"Send a cold sales email in {EMAIL_LANGUAGE} addressed to 'Dear CEO'"
    with trace("Sales Manager"):
        result = await Runner.run(sale_manager, message)


async def main():
    await sale_manager_action()

if __name__ == '__main__':
    asyncio.run(main())