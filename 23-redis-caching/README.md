Práctica 23 - Redis Caching Genérico — Camilo Romero (Jardinería)
====================================
Contenido:
- app/main.py : FastAPI app with a generic async Redis caching decorator and in-memory fallback.
- requirements.txt : packages needed (redis, fastapi, uvicorn)
- run.sh : example run command (uses uvicorn)

Instrucciones:
1. Instalar dependencias: pip install -r requirements.txt
2. Arrancar Redis localmente (opcional). Si no hay Redis, la app usa un fallback en memoria.
3. Ejecutar: bash run.sh
4. Probar endpoints:
   GET /items/1  (cached)
   POST /items/1/invalidate  (invalidar cache)
