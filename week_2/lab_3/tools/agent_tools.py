from agents import Agent
from week_2.lab_3.lab_3_instructions import (
    instructions1,
    instructions2,
    instructions3,
    subject_instructions,
    html_instructions
)

from models_list import GPT_4o_MINI, GPT_5_4, GEMINI_2_5_FLASH, LLAMA_3_2

sales_agent1 = Agent(
    name="Professional Sales Agent (gpt-5.4)",
    instructions=instructions1,
    model=GPT_5_4
)

sales_agent2 = Agent(
    name="Engaging Sales Agent (gemini-2.5-flash)",
    instructions=instructions2,
    model=GEMINI_2_5_FLASH
)

sales_agent3 = Agent(
    name="Busy Sales Agent (llama3.2)",
    instructions=instructions3,
    model=LLAMA_3_2
)

subject_writer = Agent(
    name="Email subject writer",
    instructions=subject_instructions,
    model=GPT_4o_MINI
)

html_converter = Agent(
    name="HTML email converter",
    instructions=html_instructions,
    model=GPT_4o_MINI
)

message = "Write a cold sales email"

tool_1 = sales_agent1.as_tool(tool_name="sales_agent1", tool_description=message)
tool_2 = sales_agent2.as_tool(tool_name="sales_agent2", tool_description=message)
tool_3 = sales_agent3.as_tool(tool_name="sales_agent3", tool_description=message)

subject_tool = subject_writer.as_tool(
    tool_name="subject_writer",
    tool_description="Write a subject for a cold sales email"
)
html_tool = html_converter.as_tool(
    tool_name="html_converter",
    tool_description="Convert a text email body to an HTML email body"
)