from ingestion.pdf_extractor import extract_pdf_text
from ingestion.chunker_by_paragraph import chunker_by_paragraph
from ingestion.chunker_by_token import chunker_by_token

extracted_pages = extract_pdf_text("./data/pdf/prodist_module_1.pdf")

def ingest_by_paragraph():
    title = ''
    chunked_pages = []
    for page in extracted_pages:
        chunks, title = chunker_by_paragraph(page, title)
        chunked_pages.extend(chunks) or page in extracted_pages
    return chunked_pages
