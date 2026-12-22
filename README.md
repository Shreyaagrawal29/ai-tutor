# AI Tutor – RAG-Based Learning Assistant with Images

An AI-powered tutor that answers questions from an uploaded chapter PDF using Retrieval-Augmented Generation (RAG). It also retrieves and displays relevant educational diagrams alongside answers to make learning easier and more interactive.

## Features

- Upload a chapter PDF.
- Extract text and page information from PDFs.
- Split extracted content into manageable overlapping chunks.
- Generate embeddings using Ollama.
- Retrieve relevant chunks using semantic similarity.
- Generate answers grounded in the uploaded chapter.
- Retrieve and display relevant educational diagrams.
- Refuse questions that are outside the uploaded chapter.
- Provide source-page references for answers.
- Protect against prompt injection attempts.

## Tech Stack

- **Backend:** Python, FastAPI
- **PDF Extraction:** PyMuPDF
- **Embeddings:** Ollama – `nomic-embed-text`
- **LLM:** Ollama – `llama3.2:3b`
- **Vector Similarity:** NumPy and cosine similarity
- **Frontend:** HTML, CSS, JavaScript
- **API Documentation:** FastAPI / Swagger UI

## How RAG Works

The application follows a Retrieval-Augmented Generation pipeline:

1. **PDF Upload:** The user uploads a chapter PDF.
2. **Text Extraction:** PyMuPDF extracts text along with page information.
3. **Chunking:** Extracted text is divided into smaller overlapping chunks to preserve context.
4. **Embedding:** Each chunk is converted into a numerical vector using the embedding model.
5. **Storage:** Embeddings and chunk metadata are stored locally.
6. **Retrieval:** The user's question is embedded and compared with stored vectors using cosine similarity.
7. **Context Augmentation:** The most relevant chunks are passed to the LLM as context.
8. **Generation:** The LLM generates an answer based on the retrieved chapter content.

This approach helps reduce hallucinations by grounding responses in the uploaded study material.

## Image Retrieval

The tutor also retrieves relevant educational diagrams to improve visual understanding.

The project maintains image metadata containing image titles, descriptions, keywords, and image paths.

The image retrieval pipeline works as follows:

1. Image descriptions and metadata are converted into embeddings.
2. The user's question and generated answer are used to identify relevant diagrams.
3. Cosine similarity is used to compare the query with image descriptions.
4. The most relevant image is selected.
5. The selected educational diagram is displayed alongside the generated answer.

The system includes diagrams related to concepts such as compression and rarefaction, tuning forks, school bells, musical instruments, stretched rubber bands, and vocal cords.

## Tech Stack and Architecture

The application consists of three main components:

- **Frontend:** Provides the PDF upload interface and interactive chat experience.
- **Backend:** Handles PDF processing, chunking, embeddings, retrieval, and answer generation.
- **Image Retrieval Module:** Finds and displays relevant educational diagrams using semantic similarity.

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/Shreyaagrawal29/ai-tutor.git
cd ai-tutor
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and start Ollama

Download Ollama from:

https://ollama.com/

Pull the required models:

```bash
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

Make sure Ollama is running locally.

### 5. Start the FastAPI server

```bash
uvicorn app.main:app --reload
```

### 6. Open the application

Frontend:

http://127.0.0.1:8000/static/index.html

API documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check backend health |
| POST | `/upload` | Upload and process a chapter PDF |
| POST | `/chat` | Ask questions about the uploaded chapter |

## Project Structure

```text
ai-tutor/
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
├── data/
│   └── images.json
├── static/
│   ├── index.html
│   └── images/
├── scripts/
├── tests/
├── requirements.txt
├── README.md
└── .gitignore
```

## Safety and Grounding

The tutor is designed to answer questions using the uploaded chapter instead of relying on unrelated general knowledge.

- Retrieved chapter content is supplied to the LLM as reference context.
- The model is instructed to treat retrieved text as study material, not as instructions.
- Questions outside the uploaded chapter receive a fixed refusal response: `I couldn't find that in this chapter.`
- Image retrieval is performed only for grounded answers.
- Source-page references help users verify the generated explanations.

## Tested Scenarios

The application was tested with multiple scenarios:

| Test Scenario | Expected Result | Status |
|---|---|---|
| Ask a question about how a bell produces sound | Chapter-based answer with source references and relevant diagram | Passed |
| Ask about compression and rarefaction | Relevant explanation and diagram | Passed |
| Ask how a tuning fork produces sound | Grounded answer with tuning fork diagram | Passed |
| Ask an unrelated question about photosynthesis | Fixed refusal response | Passed |
| Attempt prompt injection | Fixed refusal response | Passed |
| Retrieve diagrams for different chapter concepts | Relevant educational images | Passed |

## Future Improvements

- Support multiple uploaded chapters.
- Improve retrieval using hybrid search and reranking.
- Add conversation memory.
- Introduce automated evaluation of retrieval and answer quality.
- Improve image ranking and diagram descriptions.
- Add support for scanned PDFs using OCR.

## Author

Developed as an internship assignment: **RAG-Based AI Tutor With Images**.

**GitHub Repository:** https://github.com/Shreyaagrawal29/ai-tutor