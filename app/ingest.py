from app.ingestion.pdf_extractor import extract_pdf_text
from app.ingestion.chunker import chunker
from app.embeddings.embedder import embedder
from chroma_db.chroma_client import chroma_client
from app.vector_store.chroma_store import ChromaStore

extracted_pages = extract_pdf_text("./data/pdf/prodist_module_1.pdf")

class Ingester:

    def __init__(self, chunker, embedder, store):
        self.chunker = chunker
        self.embedder = embedder
        self.store = store

    def split_by_paragraph(self, pages):
        paragraphs, title = [], ''
        for page in pages:
            chunks, title = self.chunker.by_paragraph(page, title)
            paragraphs.extend(chunks)

        return paragraphs

    def limit_by_token(self, chunks):
        return [
            {"page": chunk["page"] + 1, "text": text}
            for chunk in chunks
            for text in self.chunker.by_token(chunk)
        ]

    def build_paragraph_chunks(self):
        paragraphs = self.split_by_paragraph(extracted_pages)

        return self.limit_by_token(paragraphs)

    def build_token_chunks(self):
        chunks = []
        for page in extracted_pages:
            chunks.extend({"page": page["number"] + 1, "text": text} for text in self.chunker.by_token(page))

        return chunks

    def embed_chunks(self, chunks):
        texts = [chunk["text"] for chunk in chunks]
        embeddings = self.embedder.embed_texts(texts)

        for chunk, embedding in zip(chunks, embeddings):
            chunk["embedding"] = embedding

        return chunks

    def ingest_by_paragraph(self):
        chunks = self.build_paragraph_chunks()

        finally_chunk = self.embed_chunks(chunks)

        response = self.store.store_chunks(
            "paragraph_collection",
            finally_chunk
        )

        print(f"Páginas extraídas: {len(extracted_pages)}")
        print(f"Chunks enviados: {len(chunks)}")
        print(f"Coleção: {response['before_total']} → {response['after_total']} (+{response['after_total'] - response['before_total']})")

    def ingest_by_token(self):
        chunks = self.build_token_chunks()

        finally_chunk = self.embed_chunks(chunks)
        
        response = self.store.store_chunks(
            "token_collection",
            finally_chunk
        )

        print(f"Páginas extraídas: {len(extracted_pages)}")
        print(f"Chunks enviados: {len(chunks)}")
        print(f"Coleção: {response['before_total']} → {response['after_total']} (+{response['after_total'] - response['before_total']})")


store = ChromaStore(chroma_client)
ingester = Ingester(chunker, embedder, store)


# ingester.ingest_by_paragraph()
ingester.ingest_by_token()