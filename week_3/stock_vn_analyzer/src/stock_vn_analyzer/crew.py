from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai import LLM

from stock_vn_analyzer.tools.stock_price_tools import fetch_historical_ohlc, fetch_stock_indicator

GPT_4o_MINI = "openai/gpt-4o-mini"
GPT_5_MINI = "openai/gpt-5-mini"
GPT_5_NANO = "openai/gpt-5-nano"
GPT_5_4 = "openai/gpt-5.4"
GPT_5_5 = "openai/gpt-5.5"

CLAUDE_SONNET_4_5 = "anthropic/claude-sonnet-4-5"

LLAMA_3_2 = LLM(
    model="ollama/llama3.2",
    base_url="http://localhost:11434"
)

RESEARCHER_MODEL = GPT_5_5
REPORTING_MODEL = GPT_5_5
TRANSLATOR_MODEL = GPT_4o_MINI



STORAGE_EMBEDDER = {
    "provider": "openai",
    "config": {
        "model_name": "text-embedding-3-small"
    }
}


@CrewBase
class StockVnAnalyzer():
    """StockVnAnalyzer crew"""

    agents: list[BaseAgent]
    tasks: list[Task]

    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['researcher'],
            llm=RESEARCHER_MODEL,
            verbose=True,
            tools=[fetch_stock_indicator, fetch_historical_ohlc]
        )

    @agent
    def reporting_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['reporting_analyst'],
            llm=REPORTING_MODEL,
            verbose=True
        )

    @agent
    def translator(self) -> Agent:
        return Agent(
            config=self.agents_config['translator'],
            llm=TRANSLATOR_MODEL,
            verbose=True
        )

    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task'],
            verbose=True,
        )

    @task
    def reporting_task(self) -> Task:
        return Task(
            config=self.tasks_config['reporting_task'],
            verbose=True,
        )

    @task
    def translate_task(self) -> Task:
        return Task(
            config=self.tasks_config['translate_task'],
            verbose=True,
            memory=False,
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            memory=True,
            embedder=STORAGE_EMBEDDER
        )
