from langchain_core.prompts import ChatPromptTemplate
from langchain_core.language_models import BaseChatModel
from sqlalchemy.orm import Session
from app.ai.prompts import SYSTEM_PROMPT
from app.repositories.chunks import search_chunks
from app.schemas.ask import ChatResponse
from app.services.knowlege import get_context

def answer(db: Session, question: str, llm: BaseChatModel) -> ChatResponse:
    context = get_context(db, question)
    if not context: 
        return ChatResponse(
            answer = "В базе знаний нет информации для ответа",
            sourse_ids = [],
            needs_human_support = True
        )
    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", "Контекст: {context}. Вопрос: {question}")
    ])

    llm = llm.with_structured_output(ChatResponse)

    chain = prompt | llm
    return chain.invoke({"context": context, "question": question})