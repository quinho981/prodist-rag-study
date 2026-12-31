from datetime import datetime

class ChromaStore:

    def __init__(self, client):
        self.client = client
        self.now = datetime.now().strftime("%Y%m%d%H%M%S")

    def store_chunks(self, collection_name: str, chunks: list):
        data = {
            "ids": [
                f"ids_{i}_{chunk['page']}_{self.now}"
                for i, chunk in enumerate(chunks)
            ],
            "embeddings": [chunk["embedding"] for chunk in chunks],
            "documents": [chunk["text"] for chunk in chunks],
            "metadatas": [{"page": chunk["page"]} for chunk in chunks],
        }

        return self.client.collection_upsert(collection_name, data)
    