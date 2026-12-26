import re

TITLE_REGEX = re.compile(
    r'^(?:Seção\s+(?P<secao>\d+(?:\.\d+)*)\s+)?'    
    r'(?P<titulo>[A-ZÀ-Ý][^\W\d_]*(?:\s+[^\W\d_]+)*)'  
    r'(?=\d+(?:-[A-Z])?\.)'                           
)

def chunker_by_paragraph(page, title=''):
    chunks = []

    for paragraph in page['text'].split(".\n"):
        paragraph = paragraph.replace('\n', '')
        if paragraph == '':
            continue

        found = TITLE_REGEX.match(paragraph)
        if found is not None:
            title = found['titulo']
            paragraph = paragraph[found.end():].strip()

        chunks.append({"page": page["number"], "text": title + " - " + paragraph})

    return chunks, title

