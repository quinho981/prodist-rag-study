import pymupdf

doc = pymupdf.open("./data/pdf/prodist_module_1.pdf")
# print(f"Page {doc.page_count}: {doc[0].get_text()} \n\n Page {doc.page_count}: {doc[1].get_text()}")

pages = [
    {"page": page.number, "text": page.get_text()} 
    for page in doc if page.number < 4
]

#full_text = "\n".join(pages)
#full_text = "\n".join([page["text"] for page in pages])
print(pages)
