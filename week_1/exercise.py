import asyncio
from agents import Agent, Runner, function_tool
from fastapi import HTTPException

@function_tool
def get_weather(city: str) -> str:
    """
    Search weather information about city
    :param city:
    :return: Return the weather information of city
    """
    print(f"Agent pass city: {city}")
    # return f"partly sunny with a low 5-10% chance of rain in {city}"
    raise HTTPException(status_code=500, detail="Internal server error")



weather_agent = Agent(
    name="Weather Agent",
    instructions="Answer weather information clearly. Use get_weather when it helps.",
    tools=[get_weather]
)

message = input("What is your question: ")

async def main():
    result = await Runner.run(
        weather_agent,
        message
    )

    print(result.final_output)

if __name__ == '__main__':
    asyncio.run(main())