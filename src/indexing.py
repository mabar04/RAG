from rank_bm25 import BM25Okapi
from models import ChunkModel


class Indexing:
    def tokenize_text(self, text: str):
        tokenized_list = []
        if not isinstance(text, str):
            raise ValueError("Not a string")
        texts = text.split()
        print(texts)
        for i, t in enumerate(texts):
            if t.endswith((".", ",")):
                t = t.removesuffix(".")
                t = t.removesuffix(",")
            if self.identify_camelcase(t):
                tokenized_list += self.split_Camelcase(t)
            elif self.identify_snakeCase(t):
                tokenized_list += self.split_Snakecase(t)
            else:
                tokenized_list.append(t)
        print(tokenized_list)

    def identify_camelcase(self, text: str):

        for i, t in enumerate(text):
            if t.isupper() and i < len(text) - 1 and text[i + 1].islower():
                return True
        return False

    def split_Camelcase(self, text):
        text_list = []
        r = 0
        for i, t in enumerate(text):
            if t.isupper() and i < len(text) - 1 and text[i + 1].islower():
                if r != i:
                    text_list.append(text[r:i])
                r = i
        text_list.append(text[r:])
        return text_list

    def identify_snakeCase(self, text: str):
        if "_" in text and text.count("_") == 1:
            return True
        return False

    def split_Snakecase(self, text: str):
        r = 0
        text_list = []
        for i, t in enumerate(text):
            if t == "_":
                text_list.append(text[r:i])
                r = i + 1
        text_list.append(text[r:])
        return text_list

    def tokenize_chunks(self, chunks: list[ChunkModel]):
        pass

    def build_index(self, tokenized_chunks: list[list[str]]):
        pass

    def save_index(self):
        pass
