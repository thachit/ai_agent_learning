from openai import OpenAI
import json
import os
import requests
from PyPDF2 import PdfReader
import gradio as gr
from pprint import pprint as p

open_api_client = OpenAI()

pushover_user = os.getenv("PUSHOVER_USER")
pushover_token = os.getenv("PUSHOVER_TOKEN")
pushover_url = "https://api.pushover.net/1/messages.json"

LINKEDIN_PDF_PATH = "me/linkedin.pdf"
SUMMARY_TXT_PATH = "me/summary.txt"

RECORD_UNKNOWN_QUESTION = "record_unknown_question"
RECORD_USER_DETAILS = "record_user_details"

record_user_details_json = {
    "name": RECORD_USER_DETAILS,
    "description": "Use this tool to record that a user is interested in being in touch and provided an email address",
    "parameters": {
        "type": "object",
        "properties": {
            "email": {
                "type": "string",
                "description": "The email address of this user"
            },
            "name": {
                "type": "string",
                "description": "The user's name, if they provided it"
            }
            ,
            "notes": {
                "type": "string",
                "description": "Any additional information about the conversation that's worth recording to give context"
            }
        },
        "required": ["email"],
        "additionalProperties": False
    }
}

record_unknown_question_json = {
    "name": RECORD_UNKNOWN_QUESTION,
    "description": "Always use this tool to record any question that couldn't be answered as you didn't know the answer",
    "parameters": {
        "type": "object",
        "properties": {
            "question": {
                "type": "string",
                "description": "The question that couldn't be answered"
            },
        },
        "required": ["question"],
        "additionalProperties": False
    }
}


def push(message):
    print(f"Push: {message} with user {pushover_user} and token {pushover_token[:2]} xxx")
    payload = {
        "user": pushover_user,
        "token": pushover_token,
        "message": message
    }
    requests.post(pushover_url, data=payload)
    print("Push completed!!!")

# push("HEY!!!")

def record_user_details(email, name="Name not provided", notes="Not provided"):
    push(f"Recording {name} with email {email} and notes {notes}")
    return {"recorded": "ok"}

def record_unknown_question(question):
    push(f"Recording {question}")
    return {"recorded": "ok"}

tools = [
    {"type": "function", "function": record_user_details_json},
    {"type": "function", "function": record_unknown_question_json}
]


def handle_tool_calls(tool_calls):
    results = []
    for tool_call in tool_calls:
        print(f"*** [handle_tool_calls] tool_call = {tool_call}")
        tool_name = tool_call.function.name
        print(f"*** [handle_tool_calls] tool_name = {tool_name}")
        arguments = json.loads(tool_call.function.arguments)
        print(f"*** [handle_tool_calls] arguments = {arguments}")
        tool = globals().get(tool_name)
        print(f"*** [handle_tool_calls] tool = {tool}")
        result = tool(**arguments) if tool else {}
        print(f"*** [handle_tool_calls] result = {result}")
        results.append({
            "role": "tool",
            "content": json.dumps(result),
            "tool_call_id": tool_call.id
        })
    return results

# globals()[RECORD_UNKNOWN_QUESTION]("this is a really hard question")

reader = PdfReader(LINKEDIN_PDF_PATH)
linkedin = ""

for page in reader.pages:
    text = page.extract_text()
    if text:
        linkedin += text

with open(SUMMARY_TXT_PATH, "r", encoding="utf-8") as f:
    summary = f.read()

name = "Ed Donner"

system_prompt = f"You are acting as {name}. You are answering questions on {name}'s website, \
particularly questions related to {name}'s career, background, skills and experience. \
Your responsibility is to represent {name} for interactions on the website as faithfully as possible. \
You are given a summary of {name}'s background and LinkedIn profile which you can use to answer questions. \
Be professional and engaging, as if talking to a potential client or future employer who came across the website. \
If you don't know the answer to any question, use your record_unknown_question tool to record the question that you couldn't answer, even if it's about something trivial or unrelated to career. \
If the user is engaging in discussion, try to steer them towards getting in touch via email; ask for their email and record it using your record_user_details tool. "

system_prompt += f"\n\n## Summary:\n{summary}\n\n## LinkedIn Profile:\n{linkedin}\n\n"
system_prompt += f"With this context, please chat with the user, always staying in character as {name}."

# print(system_prompt)

def chat(message, history):
    print(f"*** [chat] message = {message}")
    print(f"*** [chat] history = {history}")
    messages = [{
        "role": "system",
        "content": system_prompt
    }] + history + [{
        "role": "user",
        "content": message
    }]

    done = False
    while not done:
        # this is the call to LLM - see that we pass in the tools json
        response = open_api_client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            tools=tools
        )
        finish_reason = response.choices[0].finish_reason

        print(f"*** [chat] finish_reason = {finish_reason}")

        # If the LLM wants to call a tool, we do that!
        if finish_reason == "tool_calls":
            message = response.choices[0].message
            print(f"*** [chat] message = {message}")
            tool_calls = message.tool_calls
            print(f"*** [chat] tool_calls = {tool_calls}")
            results = handle_tool_calls(tool_calls)

            messages.append(message)
            messages.extend(results)
        else:
            done = True
    return response.choices[0].message.content

gr.ChatInterface(chat).launch()