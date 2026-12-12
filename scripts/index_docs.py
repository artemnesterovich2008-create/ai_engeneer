from app.ai.embeddings import EmbeddingTaskType, embed
from app.config import BASE_DIR
from app.db.session import SessionLocal
from app.repositories.chunks import add_chunks
from langchain_text_splitters import RecursiveCharacterTextSplitter

def main() -> None:
    paths = sorted((BASE_DIR / "data" / "docs").glob("*.md"))
    texts = [path.read_text(encoding = "utf-8") for path in paths]
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = 1000,
        chunk_overlap = 100
    )
    chunk = []
    for text in texts:
        chunk.extend(splitter.split_text(text))
    vectors = embed(chunk, EmbeddingTaskType.RETRIEVAL_DOCUMENT)

    with SessionLocal.begin() as db:
        add_chunks(db, chunk, vectors)
    print(f"Проиндесировано доументов: {len(chunk)}")

if __name__ == "__main__":
    main()