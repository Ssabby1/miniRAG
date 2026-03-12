from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()#创建fastapi应用 #主应用

class DoubleRequest(BaseModel):#定义请求json的结构 #请求数据模型
    number:int#规定发送的结构，数据校验

@app.post("/double")#接口地址   #接口
def double(num:DoubleRequest):#接收请求返回结果
    return{"result":num.number*2}


class SquareRequest(BaseModel):
    number:int
@app.post("/square")
def square(num:SquareRequest):
    return{"result":num.number * num.number}





class AddRequest(BaseModel):
    a:int
    b:int
@app.post("/add")
def add(req:AddRequest):
    return{"result":req.a+req.b}

class RepeatRequest(BaseModel):
    text:str
@app.post("/repeat")
def repeat(req:RepeatRequest):
    return{"result":req.text+req.text}













class PowerRequest(BaseModel):
    base:int
    exp:int
@app.post("/power")
def power(req:PowerRequest):
    return{"result":req.base**req.exp}




