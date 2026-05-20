# from dotenv import load_dotenv

# load_dotenv(override=True)

import os

openai_api_key = os.getenv('OPENAI_API_KEY')

if openai_api_key:
    print(f"OpenAI API Key exists and begins {openai_api_key[:8]}")
else:
    print("OpenAI API Key not set - please head to the troubleshooting guide in the setup folder")

from openai import OpenAI

openai_python_client = OpenAI()

question = "Please propose a hard, challenging question to assess someone's IQ. Respond only with the question."
messages = [
    {
        "role": "user",
        "content": question
    }
]

response = openai_python_client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages
)

question = response.choices[0].message.content
print(f"Question  1 = {question}")

messages = [
    {
        "role": "user",
        "content": question
    }
]

response = openai_python_client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages
)

answer = response.choices[0].message.content
print(answer)

from rich.console import Console
from rich.markdown import Markdown

console = Console()
console.print(Markdown(answer))