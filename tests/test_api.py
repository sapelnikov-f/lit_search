
from fastapi.testclient import TestClient
import app.main as main


client = TestClient(main.app)


def test_search_direct(monkeypatch):
    def mock_search(query):
        return {
            "query": query,
            "total_count": 3,
            "documents_found": 2,
            "results": [
                {"document": "first", "count": 2},
                {"document": "second", "count": 1}
            ]
        }

    monkeypatch.setattr(
        main.search_service,
        "search_corpus",
        mock_search
    )

    response = client.get(
        "/search",
        params={"query": "лес", "mode": "direct"}
    )

    assert response.status_code == 200
    assert response.json()["query"] == "лес"
    assert response.json()["total_count"] == 3
    assert response.json()["documents_found"] == 2


def test_search_morph(monkeypatch):
    def mock_search(query):
        return {
            "query": query,
            "total_count": 3,
            "documents_found": 2,
            "results": [
                {"document": "first", "count": 2},
                {"document": "second", "count": 1}
            ]
        }

    monkeypatch.setattr(
        main.search_service,
        "search_corpus_morph",
        mock_search
    )

    response = client.get(
        "/search",
        params={"query": "кошка", "mode": "morph"}
    )

    assert response.status_code == 200
    assert response.json()["query"] == "кошка"
    assert response.json()["total_count"] == 3


def test_search_without_query():
    response = client.get("/search")

    assert response.status_code == 422


def test_search_invalid_mode():
    response = client.get(
        "/search",
        params={"query": "лес", "mode": "unknown"}
    )

    assert response.status_code == 422

def test_search_empty_query():
    response = client.get(
        "/search",
        params={"query": "", "mode": "direct"}
    )

    assert response.status_code == 200
    assert response.json()["total_count"] == 0
    assert response.json()["results"] == []


def test_search_punctuation_query():
    response = client.get(
        "/search",
        params={"query": "!!!", "mode": "direct"}
    )

    assert response.status_code == 200
    assert response.json()["total_count"] == 0
    assert response.json()["results"] == []


def test_search_query_with_spaces():
    response = client.get(
        "/search",
        params={"query": "   ", "mode": "direct"}
    )

    assert response.status_code == 200
    assert response.json()["total_count"] == 0
    assert response.json()["results"] == []


def test_search_invalid_mode():
    response = client.get(
        "/search",
        params={"query": "лес", "mode": "unknown"}
    )

    assert response.status_code == 422