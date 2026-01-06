from dotenv import load_dotenv

# 🔴 MUST BE FIRST
load_dotenv()

from fastapi import FastAPI
from app.routes.upload import router as upload_router
from app.routes.chat import router as chat_router

app = FastAPI(
    title="LLM Document Q&A System",
    version="1.0"
)

app.include_router(upload_router)
app.include_router(chat_router)

@app.get("/")
def root():
    return {"status": "Backend running"}
