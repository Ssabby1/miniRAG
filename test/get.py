from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello FastAPI"}

@app.get("/ping")
def ping():
    return{"status":"OK"}

@app.get("/add") #查询参数
def add(a:int, b:int):
    return{"result": a+b} #格式：/add?a=3&b=7

@app.get("/user/{user_id}")#路径参数 直接写在路径里
def get_userid(user_id:int):
    return {"user_id":user_id}

@app.get("/hello")
def hello():
    return {"msg":"hello"}



















