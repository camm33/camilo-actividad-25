Práctica 26 - Monitoring & Profiling (Jardinería - Camilo Romero)
====================================
Contenido:
- app/main.py : FastAPI app instrumented with prometheus_client and psutil metrics (cpu, memory).
- requirements.txt : fastapi, uvicorn, prometheus_client, psutil
- run.sh : comando uvicorn
- profiler_example.py : ejemplo de usar cProfile para perf.

Instrucciones:
1. pip install -r requirements.txt
2. uvicorn app.main:app --reload --port 8002
3. Abrir /metrics para ver métricas prometheus.
4. Ejecutar python profiler_example.py para generar reporte simple.
