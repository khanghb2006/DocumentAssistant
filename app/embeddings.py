from langchain_huggingface import HuggingFaceEmbeddings

class E5Embeddings(HuggingFaceEmbeddings):
    # e5 models need a `passage` prefix for documents and `query` for questions
    
    def embed_documents(self , texts : list[str]) -> list[list[float]]:
        return super().embed_documents([f"passage: {t}" for t in texts])
    
    def embed_query(self, text: str) -> list[float]:
        return super().embed_query(f"query: {text}")
    

def build_embeddings(model_name : str) -> E5Embeddings:
    return E5Embeddings (
        model_name = model_name, # type : ignore
        encode_kwargs = {"normalize_embeddings" : True},
    )