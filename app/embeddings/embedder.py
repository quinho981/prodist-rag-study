from app.config import EMBEDDING_MODEL_NAME
from sentence_transformers import SentenceTransformer

model = SentenceTransformer(EMBEDDING_MODEL_NAME)

def embed_texts(texts):
    embeddings = model.encode(texts)

    return embeddings.tolist()
    # print(f"Embedding: {embeddings[0]} \n Embedding vector: {embeddings[0].tolist()}")
