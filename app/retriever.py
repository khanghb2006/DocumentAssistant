import sys

from langchain_core.documents import Document
 
from app.config import settings
from app.embeddings import build_embeddings
from app.store import open_store

def search(question: str , k : int = 4) -> list[tuple[Document , float]]:
    #Trả về (chunk, khoảng cách). Khoảng cách càng nhỏ càng giống.
    store = open_store(settings.chroma_dir , build_embeddings(settings.embedding_model))
    
    return store.similarity_search_with_score(question , k = k)

def main() -> None:
    question = " ".join(sys.argv[1:])
    for docs , score in search(question):
        meta = docs.metadata
        print(f"\n[{score:.3f}] {meta['source']} - trang {meta.get('page', '-')}")
        print(docs.page_content)
        
        
if __name__ == "__main__":
    main()