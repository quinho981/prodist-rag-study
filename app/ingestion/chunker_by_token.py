from transformers import AutoTokenizer
from app.config import EMBEDDING_MODEL_NAME

tokenizer = AutoTokenizer.from_pretrained(EMBEDDING_MODEL_NAME)

def chunk_by_token(page, max_tokens=128, overlap=25):
    tokens = tokenizer(
        page['text'], 
        max_length=max_tokens,
        truncation=True,
        return_overflowing_tokens=True,
        stride=overlap
    )

    return [tokenizer.decode(ids, skip_special_tokens=True) for ids in tokens["input_ids"]]
