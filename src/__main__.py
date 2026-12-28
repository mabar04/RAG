import fire
from chunking import Chunking
from indexing import Indexing


class RagCLI():

    def index(self, max_chunk_size: int = 2000):
        """Ingest data/raw/ and build the index under data/processed/."""
        pass

    def search(self,
               query: str,
               k: int):
        """Return the top-k sources for a single query."""
        pass

    def search_dataset(self,
                       dataset_path: str,
                       k: int,
                       save_directory: str):
        """Run search over a whole dataset and write a StudentSearchResults
        JSON file"""
        pass

    def answer(self, query: str, k: int):
        """Answer a single query using the retrieved context."""
        pass

    def answer_dataset(self,
                       student_search_results_path: str,
                       save_directory: str):
        """Generate answers for a dataset, producing a
        StudentSearchResultsAndAnswer JSON file."""
        pass

    def evaluate(self,
                 student_search_results_path: str,
                 dataset_path: str):
        """Report your own recall@k against a ground-truth dataset,
        for your own testing."""
        pass


def main():
    # fire.Fire(RagCLI)
    # indexing_object = Indexing()
    # indexing_object.traversing_files("data/raw/vllm-0.10.1/docs")
    # chunk = Chunking()
    # chunks = chunk.traversing_files("data/raw/vllm-0.10.1/", 2000)
    # print(chunks)
    indexing = Indexing()
    indexing.tokenize_text("LoRA allows efficient model adaptation.")
    indexing.tokenize_text("max_model_len")
    indexing.tokenize_text("torch.nn.Linear")
    indexing.tokenize_text("generateTokens")
    indexing.tokenize_text("myHTTPServer")


if __name__ == "__main__":
    main()
