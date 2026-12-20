
import app.services.search_service as search_service


def test_search_in_document(tmp_path):
    file = tmp_path / "test.txt"
    file.write_text(
        "Лес и река. Лес очень красивый.",
        encoding="utf-8"
    )

    assert search_service.search_in_document(file, "лес") == 2
    assert search_service.search_in_document(file, "река") == 1
    assert search_service.search_in_document(file, "море") == 0


def test_search_in_document_morph(tmp_path):
    file = tmp_path / "test_morph.txt"
    file.write_text(
        "Кошка гуляет. Кошки спят. Я вижу кошку.",
        encoding="utf-8"
    )

    assert search_service.search_in_document_morph(file, "кошка") == 3
    assert search_service.search_in_document_morph(file, "собака") == 0


def test_search_corpus(monkeypatch, tmp_path):
    file1 = tmp_path / "first.txt"
    file1.write_text(
        "Лес и река. Лес.",
        encoding="utf-8"
    )

    file2 = tmp_path / "second.txt"
    file2.write_text(
        "Море и лес.",
        encoding="utf-8"
    )

    monkeypatch.setattr(
        search_service,
        "get_documents",
        lambda: [file1, file2]
    )

    result = search_service.search_corpus("лес")

    assert result["query"] == "лес"
    assert result["total_count"] == 3
    assert result["documents_found"] == 2
    assert result["results"] == [
        {"document": "first", "count": 2},
        {"document": "second", "count": 1}
    ]


def test_search_corpus_morph(monkeypatch, tmp_path):
    file1 = tmp_path / "first.txt"
    file1.write_text(
        "Кошка гуляет. Кошки спят.",
        encoding="utf-8"
    )

    file2 = tmp_path / "second.txt"
    file2.write_text(
        "Я вижу кошку.",
        encoding="utf-8"
    )

    monkeypatch.setattr(
        search_service,
        "get_documents",
        lambda: [file1, file2]
    )

    result = search_service.search_corpus_morph("кошка")

    assert result["query"] == "кошка"
    assert result["total_count"] == 3
    assert result["documents_found"] == 2
    assert result["results"] == [
        {"document": "first", "count": 2},
        {"document": "second", "count": 1}
    ]


def test_search_empty_query(tmp_path):
    file = tmp_path / "empty_query.txt"
    file.write_text(
        "Лес и река. Кошка гуляет.",
        encoding="utf-8"
    )

    assert search_service.search_in_document(file, "") == 0


def test_search_punctuation_query(tmp_path):
    file = tmp_path / "punctuation.txt"
    file.write_text(
        "Лес и река. Кошка гуляет.",
        encoding="utf-8"
    )

    assert search_service.search_in_document(file, "!!!") == 0


def test_search_empty_file(tmp_path):
    file = tmp_path / "empty.txt"
    file.write_text("", encoding="utf-8")

    assert search_service.search_in_document(file, "лес") == 0
    assert search_service.search_in_document_morph(file, "лес") == 0


def test_search_corpus_empty(monkeypatch):
    monkeypatch.setattr(
        search_service,
        "get_documents",
        lambda: []
    )

    result = search_service.search_corpus("лес")

    assert result["query"] == "лес"
    assert result["total_count"] == 0
    assert result["documents_found"] == 0
    assert result["results"] == []


def test_search_corpus_no_matches(monkeypatch, tmp_path):
    file = tmp_path / "test.txt"
    file.write_text(
        "Кошка гуляет по улице.",
        encoding="utf-8"
    )

    monkeypatch.setattr(
        search_service,
        "get_documents",
        lambda: [file]
    )

    result = search_service.search_corpus("лес")

    assert result["total_count"] == 0
    assert result["documents_found"] == 0
    assert result["results"] == []

def test_search_corpus_morph_empty(monkeypatch):
    monkeypatch.setattr(
        search_service,
        "get_documents",
        lambda: []
    )

    result = search_service.search_corpus_morph("кошка")

    assert result["total_count"] == 0
    assert result["documents_found"] == 0
    assert result["results"] == []


def test_search_corpus_morph_no_matches(monkeypatch, tmp_path):
    file = tmp_path / "test.txt"
    file.write_text(
        "Собака гуляет по улице.",
        encoding="utf-8"
    )

    monkeypatch.setattr(
        search_service,
        "get_documents",
        lambda: [file]
    )

    result = search_service.search_corpus_morph("кошка")

    assert result["total_count"] == 0
    assert result["documents_found"] == 0
    assert result["results"] == []