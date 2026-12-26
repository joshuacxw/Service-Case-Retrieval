import json, chromadb
from sentence_transformers import SentenceTransformer
rows=json.load(open("data/service_reports.json"))
model=SentenceTransformer("all-MiniLM-L6-v2")
client=chromadb.PersistentClient(path="chroma_db")
col=client.get_or_create_collection("service_cases")
docs=[f"{r['instrument']} {r['symptom']} root cause: {r['root_cause']}" for r in rows]
col.upsert(ids=[str(r["id"]) for r in rows], embeddings=model.encode(docs).tolist(), documents=docs, metadatas=[{"part":r["part_required"],"days_since_pm":r["days_since_pm"]} for r in rows])
print(f"Indexed {len(rows)} cases")
