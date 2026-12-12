from typing import Annotated
from fastapi import APIRouter, Depends
from langchain_core.language_models import BaseChatModel
from app.ai.llm import get_llm
from app.db.session import get_db
from app.schemas.ask import ChatRequest, ChatResponse, Agent_request
from app.services.chat import answer
from sqlalchemy.orm import Session
from app.ai.agent import build_agent

router = APIRouter()

@router.post("/ask")
def ask(
    payload: ChatRequest,
    llm: Annotated[BaseChatModel, Depends(get_llm)],
    db: Annotated[Session, Depends(get_db)]
):
    response = answer(db, payload.question, llm)
    if response.needs_human_support:
        ...
    return response

@router.post("/agent")
def ask_agent(
    payload: Agent_request,
    llm: Annotated[BaseChatModel, Depends(get_llm)],
):
    agent = build_agent(llm)
    results = agent.invoke(
        {"messages": [("human", payload.question)]},
        config = {
            "configurable": {
                "thread_id": payload.thread_id
            }
        }
    )
    return ChatResponse(answer = results["messages"][-1].text)