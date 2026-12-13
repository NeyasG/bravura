from enum import StrEnum

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


class ScaleType(StrEnum):
    MAJOR = "major"
    MINOR = "minor"


class Root(StrEnum):
    C = "c"
    D = "d"
    E = "e"
    F = "f"
    G = "g"
    A = "a"
    B = "b"


@app.get("/")
def homepage():
    return {"msg": "Hello World"}


@app.get("/scales", response_class=HTMLResponse)
def serve_scales(root: Root | None = None, scale_type: ScaleType | None = None):
    if not root or not scale_type:
        return """
        <!DOCTYPE html>
        <html>
            <head>
                <title>Scales</title>
            </head>
            <body>
                <h1>Choose a scale</h1>
            </body>
        </html>
        """
    else:
        return f"""
        <!DOCTYPE html>
        <html>
            <head>
                <title>Scales</title>
            </head>
            <body>
                <h1>
                You chose the {root} {scale_type} scale!
                C, D, E, F, G, A, B
                </h1>
            </body>
        </html>
        """
