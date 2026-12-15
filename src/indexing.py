from pathlib import Path
from errors import ParsingError
import ast


class Indexing:
    def traversing_files(self, repo_str: str):
        data_repo = Path(repo_str)
        prefix = "data/raw/vllm-0.10.1/"
        if not data_repo.is_dir():
            raise ParsingError("The path entered is not to a folder")
        if not data_repo.is_relative_to(prefix):
            raise ParsingError("Path prefix does not start with"
                               "data/raw/vllm-0.10.1/")
        for file in data_repo.rglob("*"):
            if file.is_file():
                if file.suffix == ".py":
                    self.code_indexing(file)
                elif file.suffix == ".md" or file.suffix == ".txt":
                    self.markdowmn_indexing(file)

    def code_indexing(self, file_path: Path):
        with open(file_path, "r", encoding="utf-8") as file:
            print(file_path)
            content = file.read()
            code_tree = ast.parse(content)
            code_str = ast.dump(code_tree, indent=4)
            source_str = content.splitlines(True)
            # for line in code_str.splitlines(True):
            #     print(line)
            # for node in ast.walk(code_tree):
            #     if isinstance(node, ast.FunctionDef):
            #         print(node.end_lineno)

    def markdowmn_indexing(self, file_path: Path):
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
