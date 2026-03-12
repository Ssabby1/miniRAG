from fastapi  import APIRouter,UploadFile,HTTPException,File #File只是一个标记
from app.services import document_store
from app.services.retriever import split_text

router=APIRouter()

@router.post("/upload")
async def upload_file(file:UploadFile=File(...)): #UploadFile就是一个类型，上传的文件名叫File
    if not file.filename.endswith(".txt"):
        raise HTTPException(status_code=400,detail="只支持.txt文件")
    
    content = await file.read()

    if not content:
        raise HTTPException(status_code=400,detail="文件为空")
    
    try:    
        text = content.decode("utf-8")
    except UnicodeDecodeError:
        raise HTTPException(status_code=400,detail="文件不是UTF-8编码")
    
    document_store.document_text=text
    document_store.document_chunks = split_text(text)
    return{
        "filename":file.filename,
        "content_type":file.content_type,#文件名和文件内容都是来自UploadFile里的
        "preview":text[:200],
        "chunk_count": len(document_store.document_chunks),
        "message":"文件上传成功，已完成切块"
    }