from fastapi import APIRouter, HTTPException
from app.schemas.request import ChatRequest, QARequest
from app.services.llm import ask_llm, ask_llm_with_chunks
from app.services import document_store
from app.services.retriever import retrieve_relevant_chunks

router = APIRouter()

@router.post("/chat")
def chat(req: ChatRequest):
    answer = ask_llm(req.message)
    return {"answer": answer}

@router.post("/chat_with_file")
def chat_with_file(req: QARequest):
    if not document_store.document_chunks:
        raise HTTPException(status_code=400, detail="请先上传 txt 文档")

    relevant_chunks = retrieve_relevant_chunks(
        req.question,
        document_store.document_chunks,
        top_k=2
    )

    if not relevant_chunks:
        return {
            "question": req.question,
            "answer": "文档中没有相关信息",
            "retrieved_chunks": [],
            "chunk_count": len(document_store.document_chunks)
        }

    answer = ask_llm_with_chunks(relevant_chunks, req.question)

    return {
        "question": req.question,
        "answer": answer,
        "retrieved_chunks": relevant_chunks,
        "chunk_count": len(document_store.document_chunks)
    }