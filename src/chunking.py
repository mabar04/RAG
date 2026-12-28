from pathlib import Path
from errors import ParsingError
from langchain_text_splitters import Language, RecursiveCharacterTextSplitter
from models import ChunkModel


class Chunking:

    def __init__(self):
        self.chunks: list[ChunkModel] = []

    def traversing_files(self, repo_str: str, chunk_size: int):

        data_repo = Path(repo_str).resolve()
        prefix_path = Path("data/raw/vllm-0.10.1").resolve()

        if not data_repo.is_dir():
            raise ParsingError("The path entered is not a folder")

        if not data_repo.is_relative_to(prefix_path):
            raise ParsingError(
                "Path must be inside data/raw/vllm-0.10.1/"
            )

        for file in data_repo.rglob("*"):
            if not file.is_file():
                continue

            chunks = []

            if file.suffix == ".py":
                chunks = self.code_chunking(file, chunk_size)
            elif file.suffix == ".md":
                chunks = self.markdowmn_chunking(file, chunk_size)
            elif file.suffix == ".txt":
                chunks = self.text_chunking(file, chunk_size)
            else:
                continue

            with open(file, "r", encoding="utf-8") as f:
                content = f.read()

            for chunk in chunks:
                chunk_text = chunk.page_content
                start = chunk.metadata["start_index"]
                end = start + len(chunk_text)

                if not self.check_validity(
                    chunk_text, content, start, chunk_size
                ):
                    raise ParsingError(
                        f"Invalid chunk generated from {file}"
                    )

                self.chunks.append(
                    ChunkModel(
                        text=chunk_text,
                        file_source=str(file.relative_to(prefix_path)),
                        first_character_index=start,
                        last_character_index=end
                    )
                )

        return self.chunks

    def code_chunking(self, file_path: Path, chunk_size) -> list[str]:
        splitter = RecursiveCharacterTextSplitter.from_language(
            language=Language.PYTHON,
            chunk_size=chunk_size,
            chunk_overlap=150,
            length_function=len,
            add_start_index=True
        )

        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        chunks = splitter.create_documents([content])
        return chunks

    def markdowmn_chunking(self, file_path: Path, chunk_size) -> list[str]:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
        splitter = RecursiveCharacterTextSplitter.from_language(
            language=Language.MARKDOWN,
            chunk_size=chunk_size,
            chunk_overlap=150,
            add_start_index=True
        )

        chunks = splitter.create_documents([content])
        return chunks

    def text_chunking(self, file_path: Path, chunk_size) -> list[str]:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        splitter = RecursiveCharacterTextSplitter(
                    chunk_size=chunk_size,
                    chunk_overlap=150,
                    length_function=len,
                    add_start_index=True
                )
        chunks = splitter.create_documents([content])
        return chunks

    def check_validity(self, text: str, content: str, start_index: int,
                       chunk_size: int):
        return (text == content[start_index:len(text) + start_index]
                and len(text) <= chunk_size)
