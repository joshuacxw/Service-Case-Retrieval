from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
col = chromadb.PersistentClient(path="chroma_db").get_collection("service_cases")

@app.get("/search")
def search(q: str):
    res = col.query(query_embeddings=model.encode([q]).tolist(), n_results=5)
    return {"query": q, "results": res["metadatas"][0]}

from fastapi.responses import FileResponse

@app.get("/")
def home():
    return FileResponse("index.html")