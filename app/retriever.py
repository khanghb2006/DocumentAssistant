import sys

from functools import lru_cache

from langchain_chroma import Chroma
from langchain_core.documents import Document
 
from app.config import settings
from app.embeddings import build_embeddings
from app.store import open_store

@lru_cache(maxsize=1)
def get_store() -> Chroma:
    # Load the model and open the store once, reuse afterwards
    return open_store(settings.chroma_dir , build_embeddings(settings.embedding_model))

def search(question: str , k : int = 4) -> list[tuple[Document , float]]:
    # Returns (chunk, distance). Smaller distance = more similar.
    
    return get_store().similarity_search_with_score(question , k = k)

def search_mmr(question : str , k : int = 4) -> list[Document]:
    # Fetch 20 nearest candidates, then pick k that are relevant but not redundant
    return get_store().max_marginal_relevance_search(question , k = k , fetch_k = 20)

def main() -> None:
    question = " ".join(sys.argv[1:])
    
    print("===== SIMILARITY SEARCH =====")
    for docs , score in search(question):
        meta = docs.metadata
        print(f"\n[{score:.3f}] {meta['source']} - page {meta.get('page', '-')}")
        print(docs.page_content)
    
    print("\n===== MMR =====")
    for doc in search_mmr(question):
        print(f"{doc.metadata['source']} - page {doc.metadata.get('page', '-')}")
        
if __name__ == "__main__":
    main()