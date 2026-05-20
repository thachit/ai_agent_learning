import asyncio
from rich.console import Console
from rich.markdown import Markdown

from agents import Agent, WebSearchTool, trace, Runner
from agents.model_settings import ModelSettings

from models_list import GPT_4o_MINI, LLAMA_3_2, GPT_5_4
from week_2.lab_4.instructions import (
    PLANNER_AGENT_INSTRUCTIONS,
    SEARCH_AGENT_INSTRUCTIONS,
    EMAIL_AGENT_INSTRUCTIONS,
    REPORT_AGENT_INSTRUCTIONS
)
from week_2.lab_4.output_dto import WebSearchItem, WebSearchPlan, ReportData
from week_2.lab_4.tools import send_mail

console = Console()

MAIN_MODEL = GPT_5_4

planner_agent = Agent(
    name="PlannerAgent",
    instructions=PLANNER_AGENT_INSTRUCTIONS,
    model=MAIN_MODEL,
    output_type=WebSearchPlan
)

search_agent = Agent(
    name="Search agent",
    instructions=SEARCH_AGENT_INSTRUCTIONS,
    tools=[WebSearchTool(search_context_size="low")],
    model=MAIN_MODEL,
    model_settings=ModelSettings(tool_choice="required"),
)

email_agent = Agent(
    name="Email agent",
    instructions=EMAIL_AGENT_INSTRUCTIONS,
    tools=[send_mail],
    model=MAIN_MODEL
)

writer_agent = Agent(
    name="WriterAgent",
    instructions=REPORT_AGENT_INSTRUCTIONS,
    model=MAIN_MODEL,
    output_type=ReportData
)

async def plan_searches(query: str):
    """ Use the planner_agent to plan which searches to run for the query """
    print("========================================================================")
    print(f"\n**** [plan_searches] query = {query}")
    result = await Runner.run(planner_agent, f"Query: {query}")
    print(f"\n**** [plan_searches] result = {result.final_output}")
    return result.final_output

async def search(item: WebSearchItem):
    """ Use the search agent to run a web search for each item in the search plan """
    input = f"Search term: {item.query}\n Reason for searching: {item.reason}"
    print(f"\n**** [search] {input}")
    result = await Runner.run(search_agent, input)
    print(f"\n************>>>>> [search] result = {result.final_output}")
    return result.final_output

async def perform_searches(search_plan: WebSearchPlan):
    """ Call search() for each item in the search plan """
    print("========================================================================")
    print(f"\n**** [perform_searches] search_plan = {[item for item in search_plan.searches]}")
    tasks = [asyncio.create_task(search(item)) for item in search_plan.searches]
    results = await asyncio.gather(*tasks)
    print(f"\n**** [perform_searches] result = {[result for result in results]}")
    return results

async def write_report(query: str, search_results: list[str]):
    """ Use the writer agent to write a report based on the search results"""
    print("========================================================================")
    print(f"\n**** [write_report] query = {query}, search_result = {search_results}")
    message = f"Original query: {query}\nSummarized search results: {search_results}"
    result = await Runner.run(writer_agent, message)
    print(f"\n**** [write_report] Finished generate resport, result = {result.final_output}")
    return result.final_output

async def send_email(report: ReportData):
    """ Use the email agent to send an email with the report """
    print("Writing email...")
    result = await Runner.run(email_agent, report.markdown_report)
    print("Email sent")
    return report

async def main():
    message = "popular AI Agent frameworks in 2025"
    with trace("Research trace"):
        print("Starting research....")
        search_plan = await plan_searches(query=message)
        research_results = await perform_searches(search_plan)
        report = await write_report(query=message, search_results=research_results)
        await send_email(report)
        print("Hooray!!!")

if __name__ == '__main__':
    asyncio.run(main())