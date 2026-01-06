from fastapi import APIRouter, UploadFile, File, HTTPException
import os

from app.services.pdf_loader import extract_text_from_pdf
from app.services.text_splitter import split_text_into_chunks
from app.services.embeddings import generate_embeddings
from app.services.vector_store import FaissVectorStore
from app.core import store

router = APIRouter(prefix="/upload", tags=["Upload"])

UPLOAD_DIR = "data/uploads"
TEXT_DIR = "data/text"

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(TEXT_DIR, exist_ok=True)

@router.post("/")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files allowed")

    pdf_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(pdf_path, "wb") as f:
        f.write(await file.read())

    text = extract_text_from_pdf(pdf_path)
    if not text.strip():
        raise HTTPException(status_code=400, detail="No readable text")

    chunks = split_text_into_chunks(text)
    embeddings = generate_embeddings(chunks)

    if store.vector_store is None:
        store.vector_store = FaissVectorStore(len(embeddings[0]))

    store.vector_store.add_embeddings(embeddings, chunks)

    return {
        "message": "PDF processed and stored in FAISS",
        "total_chunks": len(chunks),
        "vector_db_size": len(store.vector_store.text_chunks)
    }
