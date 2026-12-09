import hashlib
from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings

def open_store(persist_dir : Path , embeddings : Embeddings) -> Chroma:
    return Chroma(persist_directory= str(persist_dir) , embedding_function=embeddings)

def _chunk_id(chunk : Document) -> str:
    key = f"{chunk.metadata['source']}|{chunk.metadata.get('page' , 0)}|{chunk.page_content}"
    return hashlib.sha1(key.encode("utf-8")).hexdigest()


def add_chunks(store : Chroma , chunks : list[Document]) -> int:
    unique = {_chunk_id(c) : c for c in chunks}
    store.add_documents(list(unique.values()) , ids = list(unique))
    return len(unique)