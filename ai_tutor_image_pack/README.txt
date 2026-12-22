# RAG-Based AI Tutor With Images

An AI-powered science tutor that answers questions from an uploaded chapter PDF using Retrieval-Augmented Generation (RAG) and automatically displays relevant diagrams from the chapter.

## Features

- Upload a chapter PDF.
- Extract text from the PDF.
- Split extracted text into smaller chunks.
- Generate embeddings using Ollama.
- Retrieve the most relevant chunks using semantic similarity.
- Generate answers grounded in the uploaded chapter.
- Retrieve and display relevant educational images.
- Refuse questions that cannot be answered from the chapter.
- Interactive web-based chatbot interface.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API |
| PyMuPDF | PDF text extraction |
| NumPy | Vector similarity calculations |
| Ollama | Local LLM and embeddings |
| Llama 3.2 (3B) | Answer generation |
| Nomic Embed Text | Text embeddings |
| HTML, CSS, JavaScript | Frontend |

## Project Structure

```text
ai-tutor/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── extract.py
│   ├── chunker.py
│   ├── llm.py
│   ├── store.py
│   ├── rag.py
│   └── images.py
│
├── data/
│   ├── images.json
│   └── [generated topic data]
│
├── static/
│   ├── index.html
│   └── images/
│
├── scripts/
├── tests/
├── requirements.txt
└── README.md
```

## How It Works

### 1. PDF Upload and Text Extraction

The user uploads a chapter PDF through the frontend.

The FastAPI backend:
- Validates the uploaded PDF.
- Extracts text using PyMuPDF.
- Organizes extracted text by page.

### 2. Text Chunking

The extracted text is divided into smaller overlapping chunks.

Current configuration:
- Target chunk size: approximately 140 words.
- Chunk overlap: approximately 30 words.
- Top-K retrieval: 4 chunks.

Chunking helps retrieve relevant information without sending the entire chapter to the LLM.

### 3. Embedding Generation

Each chunk is converted into a numerical vector using the Nomic Embed Text model through Ollama.

These vectors represent the semantic meaning of the text.

The vectors and corresponding chunks are stored locally.

### 4. Semantic Retrieval

When the user asks a question:
- The question is converted into an embedding.
- Cosine similarity is calculated between the query vector and stored chunk vectors.
- The four most relevant chunks are retrieved.
- A similarity threshold helps reject unrelated questions.

### 5. Answer Generation

The retrieved chunks are passed to the Llama 3.2 model as context.

The model is instructed to:
- Answer only using the retrieved chapter content.
- Avoid inventing information.
- Explain concepts in simple language.
- Refuse questions not supported by the chapter.

### 6. Image Retrieval

The project maintains an image metadata file containing:
- Image ID
- Filename
- Title
- Description
- Keywords

Image descriptions are converted into embeddings.

The user's question and generated answer are compared with the image embeddings using cosine similarity.

The most relevant image is returned if it passes the configured similarity threshold.

### 7. Frontend Display

The frontend displays:
- User questions.
- AI-generated answers.
- Relevant images.
- Retrieved source information.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check backend status |
| POST | `/upload` | Upload and index a PDF |
| POST | `/chat` | Ask a question about an uploaded chapter |
| GET | `/images/{topicId}` | Retrieve image metadata |

Interactive API documentation is available at:

`http://127.0.0.1:8000/docs`

## Installation and Setup

### Prerequisites

- Python 3.10 or above
- Ollama
- Git

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ai-tutor
```

### 2. Create and activate virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download Ollama models

```bash
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

### 5. Start Ollama

Ensure Ollama is running locally.

### 6. Start FastAPI

```bash
uvicorn app.main:app --reload
```

### 7. Open the application

Open:

`http://127.0.0.1:8000/static/index.html`

Upload a chapter PDF and start asking questions!

## Example

**Question:**

How does a bell produce sound?

**Expected behaviour:**

The AI tutor retrieves relevant information from the Sound chapter and explains that a bell produces sound through vibrations when struck.

It also retrieves and displays the relevant sound-wave diagram.

## Grounding and Safety

The system uses a context-based answering prompt to reduce hallucinations.

If the retrieved information does not support an answer, the system responds:

"I couldn't find that in this chapter."

The system also avoids retrieving an image for an answer that has been refused.

## Future Improvements

- Support multiple uploaded chapters.
- Improve image retrieval using a dedicated image-vector index.
- Add OCR support for scanned PDFs.
- Add conversation memory.
- Improve retrieval with hybrid search and reranking.
- Add automated evaluation and retrieval-quality metrics.

## Author

Developed as an internship assignment: **RAG-Based AI Tutor With Images**.
