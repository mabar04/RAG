from rank_bm25 import BM25Okapi
from models import ChunkModel


class Indexing:
    pass


class Tokenizer:
    def __init__(self, text: str):
        self.text: str = text
        self.tokenized: list[str] = []

    def basic_tokenizing(self):
        pass

    def programming_tokenizing(self):
        pass
