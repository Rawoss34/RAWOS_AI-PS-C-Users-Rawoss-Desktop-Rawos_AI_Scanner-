from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

import scanner

app = FastAPI(title="RAWOS AI")

templates = Jinja2Templates(directory="templates")


@app.get("/")
def home(request: Request):

    veriler = scanner.sonuclari_getir()

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "veriler": veriler
        }
    )