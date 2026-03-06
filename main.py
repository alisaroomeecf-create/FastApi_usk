from fastapi import FastAPI
from pyexpat.errors import messages
from starlette.responses import HTMLResponse, JSONResponse, Response, PlainTextResponse

app = FastAPI()

@app.get("/")
def root():
    data={"message":"Hello Aboba.com"}
    json_data=jsonable_encoder(data)
    return JSONResponse(content=json_data)


@app.get("/about")
def get_about():
    return {"message":"О сайте"}


@app.get("/contact")
def contact():
    data="Вы попали на страницу контакты"
    return Response(content=data,media_type="text/plain")

@app.get("/rrr")
def root():
    data="Hello rrr.com"
    return PlainTextResponse(content=data)

@app.get("/text",response_class=PlainTextResponse)
def root_text():
    return "Hello text"

@app.get("/html",response_class=HTMLResponse)
def root_html():
    return "<h1>Hello html</h1>"

@app.get("/users/{id}")
def get_user(id: int):
    return {"id_users":id}