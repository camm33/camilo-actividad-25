import sqlite3, time
DB = 'db_garden.sqlite'
conn = sqlite3.connect(DB)
cur = conn.cursor()

def time_query(q, params=()):
    t0 = time.time()
    cur.execute(q, params)
    rows = cur.fetchall()
    t1 = time.time()
    return t1-t0, len(rows)

q1 = 'SELECT * FROM plant_sales WHERE plant_id = ?;'
q2 = 'SELECT * FROM plant_sales WHERE gardener_id = ?;'
print('Running queries without index...')
print('q1', time_query(q1, (123,)))
print('q2', time_query(q2, (42,)))

print('\nCreating index on plant_id and gardener_id...')
cur.execute('CREATE INDEX IF NOT EXISTS idx_sales_plant ON plant_sales(plant_id);')
cur.execute('CREATE INDEX IF NOT EXISTS idx_sales_gardener ON plant_sales(gardener_id);')
conn.commit()
print('Running queries with index...')
print('q1', time_query(q1, (123,)))
print('q2', time_query(q2, (42,)))

conn.close()
