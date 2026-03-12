from fastapi import APIRouter
from app.schemas.request import SquareRequest,AddRequest,RepeatRequest,PowerRequest

router=APIRouter() #创建一个 APIRouter 实例，并命名为 router

@router.post("/square")
def square(req:SquareRequest):
    return{"result": req.number * req.number}

@router.post("/add")
def add(req:AddRequest):
    return{"result":req.a+req.b}

@router.post("/repeat")
def repeat(req: RepeatRequest):
    return {"result": req.text + req.text}


@router.post("/power")
def power(req: PowerRequest):
    return {"result": req.base ** req.exp}