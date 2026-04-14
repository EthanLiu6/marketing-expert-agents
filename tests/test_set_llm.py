"""
适配国内模型的接入方式，参考了openai-agents SDK里的操作手册
"""

from openai import AsyncOpenAI
from agents import (
    set_default_openai_client,
    set_default_openai_api,
    set_tracing_disabled,
    OpenAIChatCompletionsModel
)


class LLmMsg:
    BASE_URL: str = "https://api.moonshot.cn/v1"
    API_KEY: str = ""
    MODEL_NAME: str = "kimi-k2.5"

    def __init__(self, base_url, api_key, model_name):
        LLmMsg.BASE_URL = base_url
        LLmMsg.API_KEY = api_key
        LLmMsg.MODEL_NAME = model_name



# Disable tracing
set_tracing_disabled(True)

# Set API type
set_default_openai_api("chat_completions")

# Create client for Kimi
kimi_llm = LLmMsg(
    base_url='https://api.moonshot.cn/v1',
    api_key='xcxxx',
    model_name='kimi-k2.5'
)

kimi_client = AsyncOpenAI(
    base_url=LLmMsg.BASE_URL,
    api_key=LLmMsg.API_KEY
)

# Set as default
set_default_openai_client(kimi_client)

# Create model
kimi_model = OpenAIChatCompletionsModel(
    model=kimi_llm.MODEL_NAME,
    openai_client=kimi_client
)

