# Service Case Retrieval (pilot starter)
Read-only RAG over synthetic service reports. Query a failure, get top-5 similar past cases + likely part.
## Run
pip install -r requirements.txt
python index.py
python query.py "liquid detection fault anolyte tank"
## Design rule
Weight by parts changed at most recent PM/visit: what changed is prime suspect.
## Eval results & failure taxonomy
Expected parts in top 5 for 9/10 queries, successfully refused 5/5 nonsense queries , threshold of refusal is set at 1.35
Coverage failure: acquisition cable and LIS/Middleware not present in expected_parts db 
Next fix: Add cases, re-eval before advanced retrieval
