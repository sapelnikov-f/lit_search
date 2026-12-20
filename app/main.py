import app.services.search_service as search_service
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from enum import Enum

class SearchMode(str, Enum):
    DIRECT = "direct"
    MORPH = "morph"

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")
@app.get("/")
def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )

@app.get("/search")
def search(query: str, mode: SearchMode = SearchMode.DIRECT):
    if mode == SearchMode.MORPH:
        return search_service.search_corpus_morph(query)
    else:
        return search_service.search_corpus(query)
