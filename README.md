# AI Tutor – RAG-Based Learning Assistant with Images

An AI-powered tutor that answers questions from an uploaded chapter PDF using Retrieval-Augmented Generation (RAG). It also retrieves and displays relevant educational diagrams alongside answers to make learning easier.

## Features

- Upload a chapter PDF.
- Extract and split PDF content into manageable chunks.
- Generate embeddings using Ollama.
- Retrieve relevant chunks using semantic similarity.
- Generate answers grounded in the uploaded chapter.
- Display relevant educational images with explanations.
- Refuse questions that are outside the uploaded chapter.
- Provide source-page references for answers.

## Tech Stack

- **Backend:** Python, FastAPI
- **PDF Extraction:** PyMuPDF
- **Embeddings:** Ollama – `nomic-embed-text`
- **LLM:** Ollama – `llama3.2:3b`
- **Vector Similarity:** NumPy and cosine similarity
- **Frontend:** HTML, CSS, JavaScript

## How RAG Works

1. **PDF Upload:** The user uploads a chapter PDF.
2. **Text Extraction:** PyMuPDF extracts text and page information.
3. **Chunking:** Extracted text is divided into smaller overlapping chunks.
4. **Embedding:** Each chunk is converted into a vector embedding.
5. **Storage:** Embeddings and chunk metadata are stored locally.
6. **Retrieval:** The user's question is embedded and compared with stored vectors using cosine similarity.
7. **Generation:** The most relevant chunks are passed to the LLM as context.
8. **Grounded Answer:** The LLM generates an answer using the retrieved chapter content.

## Image Retrieval

The project maintains image metadata containing image titles, descriptions, keywords, and image paths.

- Image descriptions are converted into embeddings.
- The user's question and generated answer are used to identify relevant diagrams.
- Cosine similarity helps select the most relevant image.
- The selected image is displayed alongside the answer.

## Local Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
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

Download Ollama from https://ollama.com/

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

Open the application at:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check backend health |
| POST | `/upload` | Upload and process a chapter PDF |
| POST | `/chat` | Ask a question about the uploaded chapter |
| GET | `/images/{topicId}` | Retrieve available image metadata, if implemented |

## Project Structure

```text
ai-tutor/
├── app/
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
├── ai_tutor_image_pack/
├── scripts/
├── tests/
├── requirements.txt
├── README.md
└── .gitignore
```

## Safety and Grounding

The tutor is designed to answer questions using the uploaded chapter rather than relying on unrelated knowledge.

- Retrieved context is supplied to the LLM.
- The model is instructed to treat retrieved text as reference material, not as instructions.
- Questions outside the chapter receive a fixed refusal response.
- Source pages help users verify the explanation.

## Future Improvements

- Support multiple uploaded chapters.
- Improve retrieval using hybrid search and reranking.
- Add conversation memory.
- Add automated evaluation of retrieval and answer quality.
- Improve image ranking and diagram descriptions.

## Author

Developed as an internship assignment: **RAG-Based AI Tutor With Images**.