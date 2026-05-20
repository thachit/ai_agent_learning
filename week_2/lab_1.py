import asyncio
from agents import Agent, Runner, trace
from models_list import GPT_4o_MINI


agent = Agent(
    name="Jokester",
    instructions="You are a joke teller",
    model=GPT_4o_MINI
)

print(agent)

async def main():
    with trace("Telling a joke"):
        result = await Runner.run(agent, "Tell a joke about Autonomous AI Agents")
        print(result.final_output)

if __name__ == '__main__':
    asyncio.run(main())