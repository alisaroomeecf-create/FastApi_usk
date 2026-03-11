from fastapi import FastAPI, Path
from pyexpat.errors import messages
from starlette.responses import HTMLResponse, JSONResponse, Response, PlainTextResponse

app = FastAPI()

# @app.get("/")
# def root():
#     data = {"message": "Hello Aboba.COM"}
#     json_data = jsonable_encoder(data)
#     return JSONResponse(content=json_data)
#
#
# @app.get("/about")
# def get_about():
#     return {"message":"О сайте"}
#
#
# @app.get("/contact")
# def contact():
#     data="Вы попали на страницу контакты"
#     return Response(content=data,media_type="text/plain")
#
# @app.get("/rrr")
# def root():
#     data="Hello rrr.com"
#     return PlainTextResponse(content=data)
#
# @app.get("/text",response_class=PlainTextResponse)
# def root_text():
#     return "Hello text"
#
# @app.get("/html",response_class=HTMLResponse)
# def root_html():
#     return "<h1>Hello html</h1>"
#
# @app.get("/users/admin")
# def users2():
#     return {"Hello":"Admin"}
#
# @app.get("/users/{name}")
# def users(name:str = Path(min_length=3,max_length=20)):
#     return {"user_name":name}
#
# @app.get("/users/{name}/{age}")
# def users(name:str = Path(min_length=3,max_length=20),
#           age:int=Path(ge=18,lt=111)):
#     return {"name":name,"age":age}

# @app.get("/users/{phone}")
# def phone(phone:str=Path(pattern=r"^\d{12}$")):
#     return {"phone":phone}
#
# @app.get("/users")
# def model(name="Qwerty",age=24):
#     return {"user_name":name,"user_age":age}
#
# @app.get("/users/add")
# def get_model(name,age):
#     return {"user_name":name,"user_age":age}
#
#
# @app.get("/users/{phone}")
# def get_admin(phone:str=Path(pattern=r"^\S+@\S+\.\S+$")):
#     return {"phone":phone}

@app.get("/categories/{category_id}/products")
def cat(category_id:int):
    categories=[
        {"id":1,"name": hleb},
        {"id":2,"name": eda},
        {"id":3,"name": voda}
    ]
    return {"category_id":catery_id,
            "categories":categories[category_id-1]}



