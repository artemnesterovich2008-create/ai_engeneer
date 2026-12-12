from langchain.agents import create_agent
from langchain.chat_models import BaseChatModel
from langchain.tools import tool
from app.ai.prompts import SYSTEM_PROMPT
from app.db.session import SessionLocal
from app.services.knowlege import get_context
from langgraph.checkpoint.memory import InMemorySaver

memmory_saver = InMemorySaver()

@tool
def search_base(question: str):
    """Ищет документы векторным поиском по запросу пользователя"""
    with SessionLocal() as db:
        return get_context(db, question)

def build_agent(llm: BaseChatModel):
    return create_agent(
        model = llm,
        tools = [search_base],
        system_prompt = SYSTEM_PROMPT,
        checkpointer = memmory_saver
    )