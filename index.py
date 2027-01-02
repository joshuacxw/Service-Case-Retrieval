import json, chromadb
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction
ef = DefaultEmbeddingFunction()
rows=json.load(open("data/service_reports.json"))
client=chromadb.PersistentClient(path="chroma_db")
col=client.get_or_create_collection("service_cases")
docs=[f"{r['instrument']} {r['symptom']} root cause: {r['root_cause']}" for r in rows]
col.upsert(ids=[str(r["id"]) for r in rows], embeddings=ef(docs), documents=docs, metadatas=[{"part":r["part_required"],"days_since_pm":r["days_since_pm"]} for r in rows])
print(f"Indexed {len(rows)} cases")
