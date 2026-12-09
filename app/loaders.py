from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader , TextLoader
from langchain_core.documents import Document

_LOADERS = {
    ".pdf" : lambda p : PyPDFLoader(str(p)),
    ".md" : lambda p : TextLoader(str(p) , encoding="utf-8"),
    ".txt" : lambda p : TextLoader(str(p) , encoding="utf-8")
}

def load_documents(docs_dir : Path) -> list[Document]:
    docs : list[Document] = []
    for path in sorted(docs_dir.iterdir()):
        make_loader = _LOADERS.get(path.suffix.lower())
        if make_loader:
            docs.extend(make_loader(path).load())
    return docs