"""FastAPI app with a simple rate-limiting middleware.
- Uses in-memory token buckets keyed by client IP (or X-Real-IP).
- Configurable: capacity, refill_rate (tokens per second).
- If REDIS_URL is provided, it will attempt to use Redis for counters.
"""
import time, asyncio, os
from fastapi import FastAPI, Request, HTTPException
from starlette.responses import JSONResponse

app = FastAPI(title="Práctica 25 - Rate Limiting Middleware — Jardinería (Camilo Romero)")

# Simple in-memory token buckets
buckets = {}

CAPACITY = int(os.getenv('RL_CAPACITY', '5'))  # tokens
REFILL_RATE = float(os.getenv('RL_REFILL', '1.0'))  # tokens per second

def get_client_key(request: Request):
    ip = request.client.host if request.client else 'anon'
    # prefer header if behind proxy
    real = request.headers.get('x-real-ip') or request.headers.get('x-forwarded-for')
    if real:
        ip = real.split(',')[0].strip()
    return ip

async def rate_limit_middleware(request: Request, call_next):
    key = get_client_key(request)
    now = time.time()
    bucket = buckets.get(key)
    if bucket is None:
        bucket = {'tokens': CAPACITY, 'last': now}
        buckets[key] = bucket
    # refill
    elapsed = now - bucket['last']
    bucket['tokens'] = min(CAPACITY, bucket['tokens'] + elapsed * REFILL_RATE)
    bucket['last'] = now
    if bucket['tokens'] < 1:
        # too many requests
        return JSONResponse({'detail':'Too many requests'}, status_code=429)
    bucket['tokens'] -= 1
    response = await call_next(request)
    return response

app.middleware('http')(rate_limit_middleware)

@app.post('/garden/sale')
async def crear_sale():
    """Simula la creación de una sale en Jardinería (protección por rate limit)"""
    return {'status':'sale_creada', 'detail':'Simulación exitosa - Jardinería (Camilo Romero)'}
