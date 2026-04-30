from fastapi import FastAPI, UploadFile, File
import shutil
import os

from app.rag_pipeline import process_pdf, query_rag

app = FastAPI()

UPLOAD_DIR = "data/uploaded_files"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.get("/")
def root():
    return {"message": "Backend is running 🚀"}


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    process_pdf(file_path)

    return {"message": "File uploaded & processed"}


@app.get("/ask")
def ask(query: str):
    response = query_rag(query)

    return {
        "answer": response,
        "disclaimer": "Not medical advice"
    }