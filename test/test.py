from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()#

class GreetRequest(BaseModel):
    name:str
    age:int

@app.post("/greet")
def greet(req:GreetRequest):
    return{"message":f"Hello {req.name}, you are {req.age} years old"}