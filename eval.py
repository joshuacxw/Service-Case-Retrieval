import json, chromadb
from sentence_transformers import SentenceTransformer

THRESHOLD = 1.35
model = SentenceTransformer("all-MiniLM-L6-v2")
col = chromadb.PersistentClient(path="chroma_db").get_collection("service_cases")
queries = json.load(open("eval_queries.json"))

hits = refusals = total_real = total_refuse = 0
for item in queries:
    res = col.query(query_embeddings=model.encode([item["query"]]).tolist(), n_results=5)
    parts = [m["part"] for m in res["metadatas"][0]]
    best = res["distances"][0][0]
    if item["expected_part"] is None:
        total_refuse += 1
        ok = best > THRESHOLD
        refusals += ok
        print(f"{'PASS' if ok else 'FAIL'} refuse? '{item['query']}' best distance {best:.3f}")
    else:
        total_real += 1
        ok = item["expected_part"] in parts and best <= THRESHOLD
        hits += ok
        print(f"{'PASS' if ok else 'FAIL'} '{item['query']}' expected {item['expected_part']}, got {parts}, best {best:.3f}")

print(f"\nRecall@5: {hits}/{total_real}  Refusal accuracy: {refusals}/{total_refuse}")