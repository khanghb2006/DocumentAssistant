from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_google_genai import ChatGoogleGenerativeAI

from app.config import settings
from app.retriever import get_store , search

NOT_FOUND = "Không tìm thấy trong tài liệu."

SYSTEM_PROMPT = f"""You answer ONLY from the provided context.
- Do not use outside knowledge.
- After each claim, cite the source exactly as written in the context, e.g. [Array.pdf, trang 1].
- If the context does not contain the answer, reply exactly: "{NOT_FOUND}"
- Answer in Vietnamese.
- Each passage starts with a label [file, trang N] telling which document it comes from. You may use it to say where something is.
- If several different problems or documents match the question, list each one separately with its own source. Never merge them into one answer.
- If the context answers only part of the question, answer that part and say which part is missing.
- If the question compares documents, state the value from each one, then compare them. Equal values are a valid answer."""

REWRITE_PROMPT = """Rewrite the follow-up question as a standalone question in Vietnamese, using the chat history.
If it is already standalone, return it unchanged. Return only the question."""


def rewrite(question : str , history : list[tuple[str , str]]) -> str:
    if not history:
        return question
    
    # only last 3 turns older context is dropped
    chat = "\n".join(f"User: {q}\nAssistant: {a}" for q, a in history[-3:])
    messages = [
        ("system", REWRITE_PROMPT), 
        ("human", f"History:\n{chat}\n\nFollow-up: {question}")
    ]
    
    return get_llm().invoke(messages).text.strip()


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
        parts.append(f"[{name}, trang {page}] \n {doc.page_content}")
        
    return "\n\n---\n\n".join(parts)

def answer (question : str , k : int = 8):
    results = search(question , k)
    
    # Results are sorted by distance, so result[0] is closest
    if not results or results[0][1] > settings.max_distance:
        yield NOT_FOUND
        return
        
    messages = [
        ("system" , SYSTEM_PROMPT),
        ("human" , f"Context : \n {format_context(results)} \n\n Question: {question}")
    ]
    
    for chunk in get_llm().stream(messages):
        yield chunk.text


def main() -> None:
    print("Loading model...")
    get_store()
    print("Ready. Type a question (empty line to quit)")
    
    history : list[tuple[str , str]] = []
    
    while question := input("\n> ").strip():
        try:
            standalone = rewrite(question , history)
            
            if standalone != question:
                print(f"(searching: {standalone})")
                
            parts = []
            for piece in answer(standalone):
                print(piece, end="", flush=True)
                parts.append(piece)
            print()
            history.append((question, "".join(parts)))
        
        except Exception as e : 
            print(f"\n [error] {e}")
        
if __name__ == "__main__":
    main()