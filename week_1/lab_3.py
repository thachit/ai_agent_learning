import os
from openai import OpenAI
from PyPDF2 import PdfReader
from pydantic import BaseModel
import gradio as gr

openai_api_key = os.getenv('OPENAI_API_KEY')
anthropic_api_key = os.getenv('ANTHROPIC_API_KEY')
google_api_key = os.getenv('GOOGLE_API_KEY')

GPT_4O_MINI = "gpt-4o-mini"
GPT_5_MINI = "gpt-5-mini"
GPT_5_NANO = "gpt-5-nano"
CLAUDE_SONNET4_5 = "claude-sonnet-4-5"
GEMINI_2_5_FLASH = "gemini-2.5-flash"
LLAMA_3_2 = "llama3.2"

if not openai_api_key or not google_api_key:
    print("OpenAI API Key or Google API Key not set - please head to the troubleshooting guide in the setup folder")
    exit(0)

open_ai = OpenAI()

reader = PdfReader("me/linkedin.pdf")

linkedin = ""

for page in reader.pages:
    text = page.extract_text()
    if text:
        linkedin += text

# print(linkedin)

with open("me/summary.txt", "r", encoding="utf-8") as f:
    summary = f.read()

# print(summary)

name = "Ed Donner"

system_prompt = f"You are acting as {name}. You are answering questions on {name}'s website, \
particularly questions related to {name}'s career, background, skills and experience. \
Your responsibility is to represent {name} for interactions on the website as faithfully as possible. \
You are given a summary of {name}'s background and LinkedIn profile which you can use to answer questions. \
Be professional and engaging, as if talking to a potential client or future employer who came across the website. \
If you don't know the answer, say so."

system_prompt += f"\n\n## Summary:\n{summary}\n\n## LinkedIn Profile:\n{linkedin}\n\n"
system_prompt += f"With this context, please chat with the user, always staying in character as {name}."

# print(system_prompt)

class Evaluation(BaseModel):
    is_acceptable: bool
    feedback: str

evaluator_system_prompt = f"You are an evaluator that decides whether a response to a question is acceptable. \
You are provided with a conversation between a User and an Agent. Your task is to decide whether the Agent's latest response is acceptable quality. \
The Agent is playing the role of {name} and is representing {name} on their website. \
The Agent has been instructed to be professional and engaging, as if talking to a potential client or future employer who came across the website. \
The Agent has been provided with context on {name} in the form of their summary and LinkedIn details. Here's the information:"

evaluator_system_prompt += f"\n\n## Summary:\n{summary}\n\n## LinkedIn Profile:\n{linkedin}\n\n"
evaluator_system_prompt += f"With this context, please evaluate the latest response, replying with whether the response is acceptable and your feedback."

# print(evaluator_system_prompt)

def evaluator_user_prompt(reply, message, history):
    user_prompt = f"Here's the conversation between the User and the Agent: \n\n{history}\n\n"
    user_prompt += f"Here's the latest message from the User: \n\n{message}\n\n"
    user_prompt += f"Here's the latest response from the Agent: \n\n{reply}\n\n"
    user_prompt += "Please evaluate the response, replying with whether it is acceptable and your feedback."
    return user_prompt

gemini_ai = OpenAI(
    api_key=google_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

def evaluate(reply, message, history) -> Evaluation:
    messages = [{
        "role": "system",
        "content": evaluator_system_prompt
    }] + [{
        "role": "user",
        "content": evaluator_user_prompt(reply, message, history)
    }]
    response = gemini_ai.beta.chat.completions.parse(
        model=GEMINI_2_5_FLASH,
        messages=messages,
        response_format=Evaluation
    )
    return response.choices[0].message.parsed

def rerun(reply, message, history, feedback):
    updated_system_prompt = system_prompt + "\n\n## Previous answer rejected\nYou just tried to reply, but the quality control rejected your reply\n"
    updated_system_prompt += f"## Your attempted answer:\n{reply}\n\n"
    updated_system_prompt += f"## Reason for rejection:\n{feedback}\n\n"
    messages = [{"role": "system", "content": updated_system_prompt}] + history + [{"role": "user", "content": message}]
    response = open_ai.chat.completions.create(model=GPT_4O_MINI, messages=messages)
    return response.choices[0].message.content


def chat(message, history):
    if "patent" in message:
        system = system_prompt + "\n\nEverything in your reply needs to be in pig latin - \
              it is mandatory that you respond only and entirely in pig latin"
    else:
        system = system_prompt
    messages = [{"role": "system", "content": system}] + history + [{"role": "user", "content": message}]
    response = open_ai.chat.completions.create(model=GPT_4O_MINI, messages=messages)
    reply = response.choices[0].message.content

    evaluation = evaluate(reply, message, history)

    if evaluation.is_acceptable:
        print("Passed evaluation - returning reply")
    else:
        print("Failed evaluation - retrying")
        print(evaluation.feedback)
        reply = rerun(reply, message, history, evaluation.feedback)
    return reply

gr.ChatInterface(chat).launch()


# user_question = "do you hold a patent?"
#
# messages = [{"role": "system", "content": system_prompt}] + [{"role": "user", "content": user_question}]
# response = open_ai.chat.completions.create(model=GPT_4O_MINI, messages=messages)
# reply = response.choices[0].message.content
# print(f"\n*** Answer question from User = {reply}")
#
# evaluate_result = evaluate(reply, user_question, messages[:1])
# print(f"\n*** Evaluate result = {evaluate_result}")