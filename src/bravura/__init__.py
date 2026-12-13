from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


@app.get("/")
def homepage():
    return {"msg": "Hello World"}


@app.get("/scales", response_class=HTMLResponse)
def scales():
    return """
    <html>
        <head>
            <title>Scales</title>
        </head>
        <body>
            <h1>Scales!</h1>
        </body>
    </html>
    """
