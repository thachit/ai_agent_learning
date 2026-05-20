from agents import Agent, Runner, trace, function_tool
from gradio.themes.builder_app import primary_hue
from openai.types.responses import ResponseTextDeltaEvent
from typing import Dict
import sendgrid
import os
from sendgrid.helpers.mail import Mail, Email, To, Content
import asyncio

from models_list import GPT_4o_MINI, GPT_5_4

from week_2.lab_2_instructions import (
    instructions1,
    instructions2,
    instructions3,
    sale_picker_instruction,
    sale_manager_instructions as instructions,
    subject_instructions,
    html_instructions,
    email_manager_instructions
)


SENDGRID_API_KEY = os.environ.get("SENDGRID_API_KEY")

FROM_EMAIL = "nguyencothach1989@gmail.com"
TO_EMAIL = "nguyencothach1989@yahoo.com"

@function_tool
def send_email(thach: str, phuong: str):
    print(f"\n\n[send_email] thach = {thach}")
    print(f"\n\n[send_email] phuong = {phuong}")
    mail = Mail(
        from_email=FROM_EMAIL,
        to_emails=[TO_EMAIL],
        subject=thach,
        html_content=phuong
    )

    try:
        sg = sendgrid.SendGridAPIClient(api_key=SENDGRID_API_KEY)
        response = sg.send(mail)
        print(f"Status Code: {response.status_code}")
        return "Email sent successfully"
    except Exception as e:
        print(e)
        return f"Email sent unsuccessfully with error: {e}"

sales_agent1 = Agent(
    name="Professional Sales Agent",
    instructions=instructions1,
    model=GPT_4o_MINI
)

sales_agent2 = Agent(
    name="Engaging Sales Agent",
    instructions=instructions2,
    model=GPT_4o_MINI
)

sales_agent3 = Agent(
    name="Busy Sales Agent",
    instructions=instructions3,
    model=GPT_4o_MINI
)

sale_picker = Agent(
    name="sale_picker",
    instructions=sale_picker_instruction,
    model=GPT_5_4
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

email_creator_tools = [tool_1, tool_2, tool_3]
email_tools = [subject_tool, html_tool, send_email]

emailer_agent = Agent(
    name="Email Manager",
    instructions=email_manager_instructions,
    tools=email_tools,
    model=GPT_4o_MINI,
    handoff_description="Convert an email to HTML and send it"
)

sale_manager = Agent(
    name="Sales Manager",
    instructions=instructions,
    tools=email_creator_tools,
    model=GPT_4o_MINI,
    handoffs=[emailer_agent]
)

async def sale_manager_action():
    message = "Send a cold sales email addressed to 'Dear CEO'"
    with trace("Sales Manager"):
        result = await Runner.run(sale_manager, message)


async def main():
    await sale_manager_action()

if __name__ == '__main__':
    asyncio.run(main())

# async def write_cold_sales_email():
#     with trace("Parallel cold emails"):
#         results = await  asyncio.gather(
#             Runner.run(sales_agent1, message),
#             Runner.run(sales_agent2, message),
#             Runner.run(sales_agent3, message)
#         )
#
#     outputs = []
#     for result in results:
#         outputs.append(result.final_output)
#
#     emails = "Cold sales emails:\n\n" + "\n\nEmail:\n\n".join(outputs)
#     best = await Runner.run(sale_picker, emails)
#
#     print(f"Best sales email:\n{best.final_output}")
#