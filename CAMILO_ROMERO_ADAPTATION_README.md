# Adaptación para Camilo Romero — Tema principal: Jardinería (Gardening)

**Resumen rápido:** tomé la versión adaptada originalmente para *Camilo Romero - Jardinería*
y la re-personalicé para **Camilo Romero**, cambiando el tema principal a **Jardinería** y renombrando
rutas, claves, bases de datos y métricas para reflejar la profesión. Además, los nombres de archivos o
identificadores que contienen la profesión se usan en **inglés** cuando corresponde (ej. `garden`).

## Qué hice (listado paso a paso, por práctica)

1. **Práctica 23 — Caching (Redis / fallback in-memory)**
   - Actualicé el título del proyecto a: *Práctica 23 - Redis Caching Genérico — Camilo Romero (Jardinería)*.
   - Reemplazé rutas y claves de cache: `/jardinería/items/{id}` → `/garden/items/{id}`, claves `jardinería:item:{id}` → `garden:item:{id}`.
   - Cambié la función clave a `garden_item_key` y el ejemplo de `fetch` ahora devuelve datos de **Planta**:
     `{"item_id": ..., "name":"Planta X", "species":"Rosa", "planting_date":"YYYY-MM-DD", "price": ...}`.
   - README actualizado para reflejar los cambios y cómo probar el endpoint.

2. **Práctica 24 — Optimización de BD (SQLite, benchmarking)**
   - Reemplacé el esquema de jardinería por uno orientado a jardinería: tablas `plants`, `gardeners`, `plant_sales`.
   - El script `create_db.py` ahora genera `db_garden.sqlite` y puebla con plantas, jardineros y ventas de plantas.
   - `benchmark_queries.py` ejecuta consultas antes/después de crear índices (por `plant_id` y `gardener_id`).
   - Añadí `sql/create_indexes.sql` con índices sugeridos (`idx_sales_plant`, `idx_sales_gardener`, `idx_plants_species`).

3. **Práctica 25 — Middleware Rate Limiting (FastAPI)**
   - Actualicé título y cabeceras a Camilo Romero y Jardinería.
   - Endpoint de ejemplo ahora: `POST /garden/sale` (simula creación de venta de planta y está sujeto a rate limit).
   - Mensajes de respuesta ajustados para reflejar la temática de jardinería.

4. **Práctica 26 — Monitoring & Profiling** 
   - Actualicé títulos y labels de métricas: ahora la métrica de 'assignment' usa `assignment='garden'` y `student='Camilo_Romero'`.
   - Añadí mención en el `README` y verifiqué imports (como `Response`) para asegurar que `/metrics` funcione.
   - Mantuvimos métricas de CPU/memoria y añadí un gauge identificador para el trabajo del estudiante.

## Comprobaciones y pulido final
- Busqué y reemplacé todas las apariciones de *Camilo* / *jardinería* por *Camilo* / *garden* (o *Jardinería* en textos).
- Renombré internamente las bases de datos a `db_garden.sqlite` y actualicé los scripts que las crean/usan.
- Revisé los `README.md` y añadí este `CAMILO_ROMERO_ADAPTATION_README.md` con instrucciones claras.
- Mantengo fallbacks (por ejemplo, uso de Redis si está disponible; si no, fallback en memoria) para evitar dependencias obligatorias.

## Cómo ejecutar (rápido)
- Descomprime el ZIP y entra en la carpeta correspondiente (23, 24, 25, 26).
- Instala dependencias: `pip install -r requirements.txt` donde aplique.
- Ejemplos:
  * Práctica 23: `uvicorn app.main:app --reload --port 8000` → `GET /garden/items/1`
  * Práctica 24: `python create_db.py` → `python benchmark_queries.py`
  * Práctica 25: `uvicorn app.main:app --reload --port 8001` → `POST /garden/sale`
  * Práctica 26: `uvicorn app.main:app --reload --port 8002` → visitar `/metrics`

Si quieres, puedo ejecutar aquí mismo la creación de la base de datos (`create_db.py`) y el benchmark
para que veas las salidas y confirme que todo está coherente con Jardinería.

---
*Si detectas algún detalle adicional que quieras que cambie (nombres exactos, terminología en inglés o español),
lo aplico inmediatamente.*
