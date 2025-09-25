Práctica 25 - Middleware Rate Limiting (Jardinería - Camilo Romero)
================================================
Contenido:
- app/main.py : FastAPI app with a simple token-bucket rate limiter middleware (in-memory) and Redis option.
- requirements.txt : fastapi, uvicorn, redis
- run.sh : ejemplo uvicorn
Instrucciones:
1. pip install -r requirements.txt
2. uvicorn app.main:app --reload --port 8001
3. Hacer múltiples requests a /ping y observar códigos 429 cuando se excede.
