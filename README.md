# Service Case Retrieval (pilot starter)
Read-only RAG over synthetic service reports. Query a failure, get top-5 similar past cases + likely part.
## Run
pip install -r requirements.txt
python index.py
python query.py "liquid detection fault anolyte tank"
## Design rule
Weight by parts changed at most recent PM/visit: what changed is prime suspect.
