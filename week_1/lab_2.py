import os
import json
from rich.console import Console
from rich.markdown import Markdown
from openai import OpenAI
from anthropic import Anthropic

openai_api_key = os.getenv('OPENAI_API_KEY')
anthropic_api_key = os.getenv('ANTHROPIC_API_KEY')
google_api_key = os.getenv('GOOGLE_API_KEY')

GPT_5_MINI = "gpt-5-mini"
GPT_5_NANO = "gpt-5-nano"
CLAUDE_SONNET4_5 = "claude-sonnet-4-5"
GEMINI_2_5_FLASH = "gemini-2.5-flash"
LLAMA_3_2 = "llama3.2"

if not openai_api_key:
    print("OpenAI API Key not set - please head to the troubleshooting guide in the setup folder")

if not anthropic_api_key:
    print("ANTHROPIC API Key not set - please head to the troubleshooting guide in the setup folder")

console = Console()

open_ai = OpenAI()
claude_ai = Anthropic()

request = """Please come up with a challenging, \
nuanced question that I can ask a number of LLMs to evaluate their intelligence. \
Answer only with the question, no explanation."""

messages = [
    {
        "role": "user",
        "content": request
    }
]

response = open_ai.chat.completions.create(
    model=GPT_5_MINI,
    messages=messages,
)

print("\nQuestion: ")
question = response.choices[0].message.content
console.print(Markdown(question))

competitors = []
answers = []
messages = [
    {
        "role": "user",
        "content": question
    }
]

# ==================================================
model_name = GPT_5_NANO
response = open_ai.chat.completions.create(
    model=model_name,
    messages=messages
)
answer = response.choices[0].message.content
competitors.append(model_name)
answers.append(answer)

# ==================================================
model_name = CLAUDE_SONNET4_5
response = claude_ai.messages.create(
    model=model_name,
    messages=messages,
    max_tokens=1000
)

answer = response.content[0].text
competitors.append(model_name)
answers.append(answer)

# ==================================================
gemini_ai = OpenAI(
    api_key=google_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

model_name = GEMINI_2_5_FLASH
response = gemini_ai.chat.completions.create(
    model=model_name,
    messages=messages
)

answer = response.choices[0].message.content
competitors.append(model_name)
answers.append(answer)

# ==================================================

ollama = OpenAI(base_url="http://localhost:11434/v1", api_key='ollama')
model_name = LLAMA_3_2

response = ollama.chat.completions.create(
    model=model_name,
    messages=messages
)

answer = response.choices[0].message.content
competitors.append(model_name)
answers.append(answer)

# ==================================================
# print(competitors)
# print(answers)

# # It's nice to know how to use "zip"
# for competitor, answer in zip(competitors, answers):
#     print("\n\n# ==================================================\n")
#     print(f"*** Competitor: {competitor}\n")
#     console.print(Markdown(answer))

together = ""
for index, answer in enumerate(answers):
    together += f"# Response from competitor {index+1}\n\n"
    together += answer + "\n\n"

# ==================================================

judge = f"""You are judging a competition between {len(competitors)} competitors.
Each model has been given this question:

{question}

Your job is to evaluate each response for clarity and strength of argument, and rank them in order of best to worst.
Respond with JSON, and only JSON, with the following format:
{{"results": ["best competitor number", "second best competitor number", "third best competitor number", ...]}}

Here are the responses from each competitor:

{together}

Now respond with the JSON with the ranked order of the competitors, nothing else. Do not include markdown formatting or code blocks."""

judge_messages = [{"role": "user", "content": judge}]

response = open_ai.chat.completions.create(
    model=GPT_5_MINI,
    messages=judge_messages
)

results = response.choices[0].message.content
print(results)

# OK let's turn this into results!
# results_dict = json.loads(results)
# ranks = results_dict["results"]
# for index, result in enumerate(ranks):
#     competitor = competitors[int(result)-1]
#     print(f"Rank {index+1}: {competitor}")