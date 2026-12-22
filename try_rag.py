import sys
from app import extract, chunker, llm, rag

pages = extract.extract_pages(sys.argv[1])
chunks = chunker.chunk_pages(pages)
vecs = llm.embed(["search_document: " + c["text"] for c in chunks])
print(len(pages), "pages,", len(chunks), "chunks")
res = rag.answer("How does a bell produce sound?", chunks, vecs)
print(res["answer"])
print("top score:", round(res["top_score"], 3))
