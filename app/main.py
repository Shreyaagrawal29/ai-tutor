
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from . import config as C
from .extract import extract_pages
from .chunker import chunk_pages
from .llm import embed
from .store import save, load
from .rag import answer
from .images import retrieve_image, load_images


# -----------------------------
# App setup
# -----------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

app = FastAPI(
    title="RAG-Based AI Tutor",
    description="AI Tutor that answers questions from a PDF chapter and retrieves relevant images.",
    version="1.0.0"
)

app.mount(
    "/static",
    StaticFiles(directory=str(BASE_DIR / "static")),
    name="static"
)


# -----------------------------
# Request models
# -----------------------------

class ChatRequest(BaseModel):
    topicId: str
    question: str


# -----------------------------
# Health endpoint
# -----------------------------

@app.get("/health")
def health():
    return {
        "status": "ok",
        "message": "AI Tutor API is running."
    }


# -----------------------------
# Upload PDF endpoint
# -----------------------------

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    content = await file.read()

    if len(content) > C.MAX_PDF_MB * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="PDF file is too large."
        )

    if not content.startswith(b"%PDF"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file."
        )

    # Extract text from PDF
    pages = extract_pages(content)

    if not pages:
        raise HTTPException(
            status_code=400,
            detail="No readable text found in the PDF."
        )

    # Split extracted text into chunks
    chunks = chunk_pages(pages)

    if not chunks:
        raise HTTPException(
            status_code=400,
            detail="Could not create text chunks from the PDF."
        )

    # Generate embeddings for chunks
    texts = [
        "search_document: " + chunk["text"]
        for chunk in chunks
    ]

    vectors = embed(texts)

    # Generate a unique topic ID
    topic_id = uuid4().hex

    # Save chunks and embeddings
    save(topic_id, chunks, vectors)

    return {
        "topicId": topic_id,
        "filename": file.filename,
        "pages": len(pages),
        "chunks": len(chunks),
        "message": "PDF uploaded and indexed successfully."
    }


# -----------------------------
# Chat endpoint
# -----------------------------

@app.post("/chat")
def chat(request: ChatRequest):

    topic_id = request.topicId
    question = request.question.strip()

    if not topic_id.isalnum():
        raise HTTPException(
            status_code=400,
            detail="Invalid topicId."
        )

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    if len(question) > 2000:
        raise HTTPException(
            status_code=400,
            detail="Question is too long."
        )

    # Load uploaded chapter data
    data = load(topic_id)

    if data is None:
        raise HTTPException(
            status_code=404,
            detail="Topic not found. Upload the PDF first."
        )

    chunks, vectors = data

    # Generate grounded answer using RAG
    result = answer(question, chunks, vectors)

    # Retrieve relevant image only for grounded answers
    if result.get("grounded"):
        image = retrieve_image(
            question,
            result["answer"]
        )
    else:
        image = None

    result["image"] = image

    return result


# -----------------------------
# Get images endpoint
# -----------------------------

@app.get("/images/{topicId}")
def get_images(topicId: str):

    if not topicId.isalnum():
        raise HTTPException(
            status_code=400,
            detail="Invalid topicId."
        )

    # Check whether the topic exists
    data = load(topicId)

    if data is None:
        raise HTTPException(
            status_code=404,
            detail="Topic not found. Upload the PDF first."
        )

    return {
        "topicId": topicId,
        "images": load_images()
    }
