from pydantic import BaseModel, Field
from 

class ChatRequest(BaseModel):
    question: str

class ChatResponse(BaseModel):
    answer: str
    sourse_ids: list[int] = Field(
        description = "ID использованных документов"
    )
    needs_human_support: bool = Field(discriminator = "Требуется ли помощь поддержки")

class Agent_request(BaseModel):
    question: str
    thread_id:int