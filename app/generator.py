from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_google_genai import ChatGoogleGenerativeAI

from app.config import settings
from app.retriever import get_store , search

NOT_FOUND = "Không tìm thấy trong tài liệu. "

SYSTEM_PROMPT = f"""You answer ONLY from the provided context.
- Do not use outside knowledge.
- After each claim, cite the source exactly as written in the context, e.g. [Array.pdf, trang 1].
- If the context does not contain the answer, reply exactly: "{NOT_FOUND}"
- Answer in Vietnamese."""


@lru_cache(maxsize=1)
def get_llm() -> ChatGoogleGenerativeAI:
    # Read api key from .env and create the client
    load_dotenv()
    return ChatGoogleGenerativeAI(model = settings.llm_model , timeout = 30 , max_retries = 1)


def format_context(results : list[tuple[Document , float]]) -> str:
    parts = []
    for doc , _ in results:
        name = Path(doc.metadata["source"]).name
        page = doc.metadata.get("page" , 0) + 1
        parts.append(f"[{name} , trang {page}] \n {doc.page_content}")
        
    return "\n\n---\n\n".join(parts)

def answer (question : str , k : int = 4) -> str:
    results = search(question , k)
    
    # Results are sorted by distance, so result[0] is closest
    if not results or results[0][1] > settings.max_distance:
        return NOT_FOUND
        
    messages = [
        ("system" , SYSTEM_PROMPT),
        ("human" , f"Context : \n {format_context(results)} \n\n Question: {question}")
    ]
    
    return get_llm().invoke(messages).text


def main() -> None:
    print("Loading model...")
    get_store()
    print("Ready. Type a question (empty line to quit)")
    while question := input("\n> ").strip():
        print(answer(question))
        
if __name__ == "__main__":
    main()