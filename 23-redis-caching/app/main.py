"""FastAPI app demonstrating generic Redis caching with TTL (adapted for Jardinería - Camilo Romero) and in-memory fallback.
Endpoints:
- GET /items/{item_id}  : returns item (cached)
- POST /items/{item_id}/invalidate : invalidates cache for item
"""
from fastapi import FastAPI, HTTPException
from functools import wraps
import asyncio
import pickle
import time
import os

app = FastAPI(title="Práctica 23 - Redis Caching Genérico — Camilo Romero (Jardinería)")

# Try to import redis asyncio client; if not available or connection fails, use in-memory dict.
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
redis_client = None
USE_REDIS = False
try:
    import redis.asyncio as redis_async
    redis_client = redis_async.from_url(REDIS_URL)
    # a simple ping to check connection; if fails we'll fallback
    try:
        # ping is coroutine
        asyncio.get_event_loop().run_until_complete(redis_client.ping())
        USE_REDIS = True
    except Exception:
        USE_REDIS = False
except Exception:
    USE_REDIS = False

# in-memory cache fallback
mem_cache = {}

def cache_async(key_fn=None, ttl=60):
    """Generic async cache decorator.
    key_fn: function (args, kwargs) -> string key
    ttl: seconds
    """
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            key = key_fn(*args, **kwargs) if key_fn else f"{func.__name__}:{args}:{kwargs}"
            if USE_REDIS and redis_client:
                try:
                    raw = await redis_client.get(key)
                    if raw is not None:
                        try:
                            return pickle.loads(raw)
                        except Exception:
                            pass
                except Exception:
                    # fallback to mem cache if redis errors
                    pass
            # check mem cache
            entry = mem_cache.get(key)
            if entry:
                value, expires = entry
                if time.time() < expires:
                    return value
                else:
                    mem_cache.pop(key, None)
            # call actual function
            result = await func(*args, **kwargs)
            # store
            try:
                if USE_REDIS and redis_client:
                    await redis_client.set(key, pickle.dumps(result), ex=ttl)
                else:
                    mem_cache[key] = (result, time.time() + ttl)
            except Exception:
                mem_cache[key] = (result, time.time() + ttl)
            return result
        return wrapper
    return decorator

# Example "database" function
async def fetch_item_from_db(item_id: int):
    # Simulate expensive IO
    await asyncio.sleep(0.5)
    if item_id <= 0:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"item_id": item_id, "name": f"Planta {item_id}", "species": "Rosa", "planting_date": "2024-05-01", "price": round(item_id * 3.5,2)}

# key function
def garden_item_key(item_id: int):
    return f"garden:item:{item_id}"

@app.get("/garden/items/{item_id}")
@cache_async(key_fn=lambda item_id: garden_item_key(int(item_id)), ttl=30)
async def get_item(item_id: int):
    """Camilo Romero — Jardinería: devuelve producto farmacéutico simulado"""
    return await fetch_item_from_db(item_id)

@app.post("/garden/items/{item_id}/invalidate")
async def invalidate_item(item_id: int):
    key = item_key(int(item_id))
    if USE_REDIS and redis_client:
        try:
            await redis_client.delete(key)
        except Exception:
            mem_cache.pop(key, None)
    else:
        mem_cache.pop(key, None)
    return {"status": "ok", "invalidated": key}
