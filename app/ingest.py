from app.chunking import split_documents
from app.config import settings
from app.embeddings import build_embeddings
from app.loaders import load_documents
from app.store import add_chunks , open_store

def main() -> None:
    docs = load_documents(settings.docs_dir)
    chunks = split_documents(docs , settings.chunk_size , settings.chunk_overlap)
    store = open_store(settings.chroma_dir , build_embeddings(settings.embedding_model))
    added = add_chunks(store , chunks)
    
    print(f"{len(docs)} pages -> {added} chunks, store now has {store._collection.count()}")
    

if __name__ == "__main__":
    main()
    