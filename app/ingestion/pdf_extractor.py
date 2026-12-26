import pymupdf

def extract_pdf_text(pdf_path):
    doc = pymupdf.open(pdf_path)
    pages = [
        {"number": page.number, "text": page.get_text()} 
        for page in doc if page.number < 4
    ]
    return pages
    
# pages = extract_pdf_text("./data/pdf/prodist_module_1.pdf")
# print(f"Page {doc.page_count}: {doc[0].get_text()} \n\n Page {doc.page_count}: {doc[1].get_text()}")
