import re
from transformers import AutoTokenizer
from app.config import EMBEDDING_MODEL_NAME

TITLE_REGEX = re.compile(
    r'^(?:Seção\s+(?P<secao>\d+(?:\.\d+)*)\s+)?'    
    r'(?P<titulo>[A-ZÀ-Ý][^\W\d_]*(?:\s+[^\W\d_]+)*)'  
    r'(?=\d+(?:-[A-Z])?\.)'                           
)

class Chunker:

    def __init__(self, max_tokens=128, overlap=25):
        self.tokenizer = AutoTokenizer.from_pretrained(EMBEDDING_MODEL_NAME)
        self.max_tokens = max_tokens
        self.overlap = overlap

    def by_token(self, page):
        tokens = self.tokenizer(
            page['text'], 
            max_length=self.max_tokens,
            truncation=True,
            return_overflowing_tokens=True,
            stride=self.overlap
        )

        return [self.tokenizer.decode(ids, skip_special_tokens=True) for ids in tokens["input_ids"]]

    def by_paragraph(self, page, title=''):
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

chunker = Chunker()