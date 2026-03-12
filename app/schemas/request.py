#请求模型 所有请求模型都放在这里

from pydantic import BaseModel


class SquareRequest(BaseModel):
    number: int


class AddRequest(BaseModel):
    a: int
    b: int


class RepeatRequest(BaseModel):
    text: str


class PowerRequest(BaseModel):
    base: int
    exp: int

class ChatRequest(BaseModel):
    message:str

class QARequest(BaseModel):
    question:str
    