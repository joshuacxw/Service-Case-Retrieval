import sys, chromadb
from sentence_transformers import SentenceTransformer
q=" ".join(sys.argv[1:]) or "liquid detection fault"
model=SentenceTransformer("all-MiniLM-L6-v2")
col=chromadb.PersistentClient(path="chroma_db").get_collection("service_cases")
res=col.query(query_embeddings=model.encode([q]).tolist(), n_results=5)
for doc,meta,dist in zip(res["documents"][0],res["metadatas"][0],res["distances"][0]):
    print(f"[{dist:.3f}] {doc} | part: {meta['part']} | days since PM: {meta['days_since_pm']}")
