Adaptación realizada: Camilo Romero - Asignación "Jardinería"
===================================================================
Se tomaron las prácticas existentes (23-26) y se personalizaron para la
asignación 'Jardinería' a nombre de Camilo Romero. Cambios principales:

- Práctica 23 (Caching):
  * Endpoints renombrados a /garden/items/{id}
  * Claves de cache tipo garden:item:{id}
  * Ejemplo de respuesta con campos de planta (lot, expiry, price)
  * README y título actualizados con el nombre del estudiante.

- Práctica 24 (DB Optimization):
  * Nuevo esquema DB: products, customers, sales (db_garden.sqlite)
  * Scripts para poblar productos, clientes y sales (más realistas para garden)
  * Queries de benchmark adaptadas y scripts SQL con índices recomendados.

- Práctica 25 (Rate Limiting):
  * Endpoint simulado POST /garden/sale protegido por rate limiter
  * README y título actualizados con el nombre del estudiante.

- Práctica 26 (Monitoring & Profiling):
  * Títulos actualizados. Métrica adicional 'assignment_info' con labels
    assignment='garden' y student='Camilo_Romero'
  * Se corrigió import de Response si faltaba.

Cómo ejecutar: dentro de cada carpeta hay README y run.sh (donde aplica).

Observaciones:
- Las adaptaciones son de ejemplo y conservan los fallbacks (p. ej. Redis in-memory).
- Si quieres que genere también prácticas 19-22 adaptadas, indícalo y las crearé.
