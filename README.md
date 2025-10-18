# FastAPI Starter

A minimal FastAPI example with simple in-memory CRUD.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then visit:

- Swagger Docs → http://localhost:8000/docs
- ReDoc → http://localhost:8000/redoc

## Run with Docker

```bash
docker build -t fastapi-starter:latest .
docker run --rm -p 8000:8000 fastapi-starter:latest
```

## Example requests

Create an item:

```bash
curl -X POST http://localhost:8000/items \
 -H "Content-Type: application/json" \
 -d '{"name":"Book","description":"A sample"}'
```

List items:

```bash
curl http://localhost:8000/items
```
