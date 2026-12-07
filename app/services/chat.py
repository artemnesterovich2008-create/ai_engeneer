from langchain_core.prompts import ChatPromptTemplate
from langchain_core.language_models import BaseChatModel
from sqlalchemy.orm import Session
from app.ai.prompts import SYSTEM_PROMPT
from app.repositories.chunks import search_chunks
from app.services.knowlege import get_context

def answer(db: Session, question: str, llm: BaseChatModel):
    context = get_context(db, question)

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", "Контекст: {context}. Вопрос: {question}")
    ])

    chain = prompt | llm
    return chain.invoke({"context": context, "question": question}).text