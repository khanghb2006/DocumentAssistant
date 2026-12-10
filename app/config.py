from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Settings:
    docs_dir : Path = Path("data/docs")
    chroma_dir : Path = Path("chroma_db")
    embedding_model : str = "intfloat/multilingual-e5-small"
    chunk_size : int = 800 
    chunk_overlap : int = 80
    
settings = Settings()