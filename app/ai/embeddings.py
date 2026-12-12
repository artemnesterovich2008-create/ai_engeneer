from enum import StrEnum
from openai import OpenAI
from app.config import settings

class EmbeddingTaskType(StrEnum):
    RETRIEVAL_DOCUMENT = "passage"
    RETRIEVAL_QUERY = "query"


def embed(texts: list[str], task_type: EmbeddingTaskType) -> list[list[float]]:
    with OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=settings.api_key) as client:
        response = client.embeddings.create(
            model=settings.embedding_model,
            input=texts,
            dimensions=settings.embedding_dimensions,
            encoding_format="float",
            extra_body={
                "input_type": task_type.value,
                "truncate": "END"
            }
        )
    
    return [item.embedding for item in response.data]