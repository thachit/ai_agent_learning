import os
from openai import AsyncOpenAI
from agents import OpenAIChatCompletionsModel

GPT_4o_MINI = "gpt-4o-mini"
GPT_5_MINI = "gpt-5-mini"
GPT_5_NANO = "gpt-5-nano"
GPT_5_4 = "gpt-5.4"
GPT_5_5 = "gpt-5.5"

openai_api_key = os.getenv('OPENAI_API_KEY')
anthropic_api_key = os.getenv('ANTHROPIC_API_KEY')
google_api_key = os.getenv('GOOGLE_API_KEY')
ollama_api_key = 'ollama'

# Ollama models (localhost)
OLLAMA_BASE_URL = "http://localhost:11434/v1"
ollama_client = AsyncOpenAI(base_url=OLLAMA_BASE_URL, api_key=ollama_api_key)
LLAMA_3_2 = OpenAIChatCompletionsModel(model="llama3.2", openai_client=ollama_client)

# Gemini models
GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
gemini_client = AsyncOpenAI(base_url=GEMINI_BASE_URL, api_key=google_api_key)
GEMINI_2_5_FLASH = OpenAIChatCompletionsModel(model="gemini-2.5-flash", openai_client=gemini_client)
GEMINI_2_5_PRO = OpenAIChatCompletionsModel(model="gemini-2.5-pro", openai_client=gemini_client)
GEMINI_3_1_PRO = OpenAIChatCompletionsModel(model="gemini-3.1-pro-preview", openai_client=gemini_client)

# Anthropic models
ANTHROPIC_BASE_URL = "http://0.0.0.0:4000"
anthropic_client = AsyncOpenAI(base_url=ANTHROPIC_BASE_URL, api_key=anthropic_api_key)
CLAUDE_SONNET4_5 = OpenAIChatCompletionsModel(model="claude-sonnet-4-5", openai_client=anthropic_client)


# DEEPSEEK_BASE_URL = "https://api.deepseek.com/v1"
# GROQ_BASE_URL = "https://api.groq.com/openai/v1"


