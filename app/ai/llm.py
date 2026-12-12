from functools import cache
from langchain_openai import ChatOpenAI
from langchain_core.language_models import BaseChatModel
from app.config import settings

@cache
def get_llm() -> BaseChatModel:
    return ChatOpenAI(
        model=settings.chat_model,
        api_key=settings.api_key,
        base_url="https://integrate.api.nvidia.com/v1",
        timeout=30,
        max_retries=0,
    )