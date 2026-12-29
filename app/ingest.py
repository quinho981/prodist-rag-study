from app.ingestion.pdf_extractor import extract_pdf_text
from app.ingestion.chunker_by_paragraph import chunk_by_paragraph
from app.ingestion.chunker_by_token import chunk_by_token
from app.embeddings.embedder import embed_texts

extracted_pages = extract_pdf_text("./data/pdf/prodist_module_1.pdf")

def split_by_paragraph(pages):
    paragraphs, title = [], ''
    for page in pages:
        chunks, title = chunk_by_paragraph(page, title)
        paragraphs.extend(chunks)

    return paragraphs

def limit_by_token(chunks):
    return [
        {"page": chunk["page"] + 1, "text": text}
        for chunk in chunks
        for text in chunk_by_token(chunk)
    ]

def build_paragraph_chunks():
    paragraphs = split_by_paragraph(extracted_pages)

    return limit_by_token(paragraphs)

def build_token_chunks():
    chunks = []
    for page in extracted_pages:
        chunks.extend({"page": page["number"] + 1, "text": text} for text in chunk_by_token(page))

    return chunks

def embed_chunks(chunks):
    texts = [chunk["text"] for chunk in chunks]
    embeddings = embed_texts(texts)

    for chunk, embedding in zip(chunks, embeddings):
        chunk["embedding"] = embedding

    return chunks

def ingest_by_paragraph():
    chunks = build_paragraph_chunks()

    return embed_chunks(chunks)


def ingest_by_token():
    chunks = build_token_chunks()

    return embed_chunks(chunks)

print(ingest_by_paragraph())