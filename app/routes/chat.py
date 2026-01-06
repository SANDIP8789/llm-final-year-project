from fastapi import APIRouter, HTTPException
from app.models.schemas import ChatRequest, ChatResponse
from app.services.embeddings import model
from app.services.rag import generate_answer
from app.core import store

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest):
    if store.vector_store is None:
        raise HTTPException(status_code=400, detail="No documents uploaded yet")

    question = request.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty")

    q_embedding = model.encode(question)
    chunks = store.vector_store.similarity_search(q_embedding)

    context = "\n".join(chunks)
    answer = generate_answer(context, question)

    return ChatResponse(answer=answer)
