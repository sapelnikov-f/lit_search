from app.services.normalizer import tokenize, lemmatize, lemmatize_text




def test_tokenize():
    assert tokenize("ЛюБовЬ и гОЛубИ") == ["любовь", "и", "голуби"]
    assert tokenize("Казнить нельзя, помиловать!") == ["казнить", "нельзя", "помиловать"]
    assert tokenize("") == []

def test_lemmatize():
    assert lemmatize("кошки") == "кошка"
    assert lemmatize("кошкой") == "кошка"
    assert lemmatize("машины") == "машина"


def test_lemmatize_text():
    assert lemmatize_text("Кошки гуляют по улицам") == [
        "кошка", "гулять", "по", "улица"
    ]
    assert lemmatize_text("") == []