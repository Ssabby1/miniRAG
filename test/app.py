from fastapi import FastAPI

app = FastAPI()

@app.get("/ping")
def ping():
    return {"message": "pong"}

@app.get("/")
def root():
    return {"status": "ok", "hint": "try /ping"}

@app.get("/hello")
def hello(name : str):
    return {"hello":name}

@app.get("/add")
def add(a: int, b: int):
    return {"result": a+b}

@app.get("/square")
def square(x: int):
    return {"result": x*x}

@app.get("/repeat")
def repeat(text:str):
    return{"result": text+text}

@app.get("/compare")
def compare(a: int, b: int):
    return {"result": max(a, b)}

@app.get("/ask")
def ask(question:str):
    docs = [
    "RAG stands for Retrieval-Augmented Generation. It combines retrieval with generation.",
    "FastAPI is a Python web framework for building APIs quickly.",
    "A virtual environment (venv) isolates Python dependencies per project."
]
    context = "No relevant document found."

    q = question.lower()
    for doc in docs:
        if "rag" in q:
            context = doc
            break


    answer = "This is a mock answer for: " + question
    return{"question": question,
    "context": context,
    "answer": answer}

@app.post("/echo")
def echo(message: str):
    return {"reply": message}
