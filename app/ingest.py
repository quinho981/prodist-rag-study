from ingestion.pdf_extractor import extract_pdf_text
from ingestion.chunker_by_paragraph import chunker_by_paragraph

extracted_pages = extract_pdf_text("./data/pdf/prodist_module_1.pdf")
chunked_pages = [chunker_by_paragraph(page["text"]) for page in extracted_pages]

print(chunked_pages[0])