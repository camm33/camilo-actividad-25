"""FastAPI app exposing Prometheus metrics and system metrics via psutil."""
from fastapi import FastAPI, Request, Response
from prometheus_client import CollectorRegistry, generate_latest, Gauge, CONTENT_TYPE_LATEST
import psutil, time, threading
import os

app = FastAPI(title='Práctica 26 - Monitoring & Profiling — Jardinería (Camilo Romero)')

registry = CollectorRegistry()
g_cpu = Gauge('app_cpu_percent', 'CPU percent', registry=registry)
g_mem = Gauge('app_mem_used_bytes', 'Memory used in bytes', registry=registry)
g_requests = Gauge('app_requests_total_example', 'Example request counter', registry=registry)
g_assignment = Gauge('assignment_info', 'Assignment label (dummy metric)', ['assignment','student'], registry=registry)

def collect_metrics_background(interval=5):
    while True:
        try:
            g_cpu.set(psutil.cpu_percent(interval=None))
            g_mem.set(psutil.virtual_memory().used)
        except Exception:
            pass
        time.sleep(interval)

t = threading.Thread(target=collect_metrics_background, daemon=True)
# set a labeled metric for identification
try:
    g_assignment.labels(assignment='garden', student='Camilo_Romero').set(1)
except Exception:
    pass
t.start()

@app.get('/metrics')
async def metrics():
    # also set a sample request metric
    g_requests.inc()
    data = generate_latest(registry)
    return Response(content=data, media_type=CONTENT_TYPE_LATEST)

@app.get('/')
async def root():
    return {'status':'ok', 'note':'Visita /metrics para Prometheus'}
