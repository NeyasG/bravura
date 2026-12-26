import pathlib

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from bravura.theory import Root, ScaleType, notes_of_scale

app = FastAPI()

bravura_directory = pathlib.Path(__file__).parent
templates_directory = bravura_directory / "templates"
templates = Jinja2Templates(directory=templates_directory)


@app.get("/")
def homepage():
    return {"msg": "Hello World"}


@app.get("/scales", response_class=HTMLResponse)
def serve_scales(
    request: Request,
    root: Root | None = None,
    scale_type: ScaleType | None = None,
):
    if root and scale_type:
        notes = notes_of_scale(root, scale_type)
        return templates.TemplateResponse(
            request=request,
            name="show_scale.html",
            context={"root": root, "scale_type": scale_type, "notes": notes},
        )
    else:
        return templates.TemplateResponse(request=request, name="choose_scale.html")
