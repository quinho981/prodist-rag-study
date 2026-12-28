from ingestion.pdf_extractor import extract_pdf_text
from ingestion.chunker_by_paragraph import chunk_by_paragraph
from ingestion.chunker_by_token import chunk_by_token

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

def ingest_by_paragraph_with_token_limit():
    paragraphs = split_by_paragraph(extracted_pages)
    return limit_by_token(paragraphs)

def ingest_by_token():
    chunks = []
    for page in extracted_pages:
        chunks.extend({"page": page["number"] + 1, "text": text} for text in chunk_by_token(page))
    return chunks
