import re
import pymorphy3

morph = pymorphy3.MorphAnalyzer()

def tokenize(text):
    text = text.lower()
    tokens = re.findall(r"[А-Яа-яЁё]+", text)
   
    return tokens

def lemmatize(word):
    word = word.lower()

    parsed = morph.parse(word)[0]
    return parsed.normal_form

def lemmatize_text(text):
    tokens = tokenize(text)
    lemmatized_tokens = [lemmatize(token) for token in tokens]
    return lemmatized_tokens

