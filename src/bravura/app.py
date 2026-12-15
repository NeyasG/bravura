from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from bravura.theory import Root, ScaleType, notes_of_scale

app = FastAPI()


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
                {", ".join(notes_of_scale(root, scale_type))}
                </h1>
            </body>
        </html>
        """
