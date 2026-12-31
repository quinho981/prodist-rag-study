from app.config import EMBEDDING_MODEL_NAME
from sentence_transformers import SentenceTransformer

class Embedder:

    def __init__(self):
        self.model = SentenceTransformer(EMBEDDING_MODEL_NAME)

    def embed_texts(self, texts: str):
        embeddings = self.model.encode(texts)

        return embeddings.tolist()
        # print(f"Embedding: {embeddings[0]} \n Embedding vector: {embeddings[0].tolist()}")

embedder = Embedder()
