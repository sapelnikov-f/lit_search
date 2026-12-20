from pathlib import Path


documents_directory = Path(__file__).parent.parent.parent / "documents"

def get_documents():
    return list(documents_directory.glob("*.txt"))

def read_document(path: Path):
    with open(path, encoding="utf-8") as file:
        for line in file:
            yield line
    
    


