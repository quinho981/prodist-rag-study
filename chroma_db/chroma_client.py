import os
from datetime import datetime
import chromadb

class ChromaClient:

    def __init__(self, host: str | None = None, port: int | None = None):
        self.chroma_client = chromadb.HttpClient(
            host=host or os.getenv("CHROMA_HOST", "db"),
            port=port or int(os.getenv("CHROMA_PORT", "8000"))
        )
    
    def get_or_create_collection(self, collection_name: str):
        return self.chroma_client.get_or_create_collection(
            name=collection_name,
            metadata={"created": str(datetime.now())}
        )

    def collection_peek(self, collection_name: str):
        collection = self.get_or_create_collection(collection_name)

        return collection.peek()
    
    def collection_count(self, collection_name: str):
        collection = self.get_or_create_collection(collection_name)

        return collection.count()

    def collection_upsert(self, collection_name: str, data: dict) -> dict:
        collection = self.get_or_create_collection(collection_name)
        before_total = collection.count()

        collection.upsert(
            ids=data["ids"],
            embeddings=data["embeddings"],
            documents=data["documents"],
            metadatas=data.get("metadatas"),
        )

        after_total = collection.count()
        
        return {
            "before_total": before_total,
            "after_total": after_total
        }

    def list_collections(self):
        return self.chroma_client.list_collections()

    def collection_get_ids(self, collection_name: str, ids: list):
        collection = self.get_or_create_collection(collection_name)
        return collection.get(ids=ids)

chroma_client = ChromaClient()

# results = collection.query(
#     query_texts=["This is a query document about florida"], # Chroma will embed this for you
#     n_results=2 # how many results to return
# )

# print(results['distances'])