from app.services.normalizer import tokenize, lemmatize_text, lemmatize
from app.services.document_service import read_document, get_documents

from pathlib import Path


def search_in_document(path:Path, query:str):
    count = 0;
    query = query.lower()
    for line in read_document(path):
        tokens = tokenize(line)
        count += tokens.count(query)
    return count


def search_corpus(query:str):
    results = []
    total_count = 0
    documents_found = 0
    for path in get_documents():
        count = search_in_document(path, query)
        if count > 0:
            results.append({"document": path.stem, "count": count})
            total_count += count
            documents_found += 1

    return({"query": query, "total_count": total_count, "documents_found": documents_found, "results": results})

def search_in_document_morph(path: Path, query: str):
    count = 0
    lemmatized_query = lemmatize(query)
    for line in read_document(path):
        lemmatizes_tokens = lemmatize_text(line)
        count += lemmatizes_tokens.count(lemmatized_query)
    return count

def search_corpus_morph(query:str):
    results = []
    total_count = 0
    documents_found = 0
    for path in get_documents():
        count = search_in_document_morph(path, query)
        if count > 0:
            results.append({"document": path.stem, "count": count})
            total_count += count
            documents_found += 1

    return({"query": query, "total_count": total_count, "documents_found": documents_found, "results": results})