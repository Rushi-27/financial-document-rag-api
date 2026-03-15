from fastapi import FastAPI, UploadFile, File, Depends
import shutil
from database import Base, engine
from schemas import SearchQuery
from rag import index_document, search
from pypdf import PdfReader

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Financial Document API running"}


@app.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):
    
    path = f"documents/{file.filename}"

    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {"message": "upload", "file": file.filename}


@app.post("/rag/index-document")
def index_doc(file_path: str):

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text()

    index_document(text)

    return {"message": "Document indexed"}


@app.post("/rag/search")
def rag_search(data: SearchQuery):

    results = search(data.query)

    return {"results": results}


@app.get("/documents")
def list_documents():
    import os
    return {"documents": os.listdir("documents")}
