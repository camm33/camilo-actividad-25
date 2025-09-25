import sqlite3, random, time, datetime
DB = 'db_garden.sqlite'
conn = sqlite3.connect(DB)
cur = conn.cursor()
cur.execute('DROP TABLE IF EXISTS plants;')
cur.execute('DROP TABLE IF EXISTS gardeners;')
cur.execute('DROP TABLE IF EXISTS plant_sales;')
cur.execute('''
CREATE TABLE plants (
    id INTEGER PRIMARY KEY,
    name TEXT,
    species TEXT,
    price REAL,
    stock INTEGER,
    planting_date TEXT
);
''')
cur.execute('''
CREATE TABLE gardeners (
    id INTEGER PRIMARY KEY,
    name TEXT,
    cedula TEXT
);
''')
cur.execute('''
CREATE TABLE plant_sales (
    id INTEGER PRIMARY KEY,
    plant_id INTEGER,
    gardener_id INTEGER,
    quantity INTEGER,
    total REAL,
    created_at TEXT,
    FOREIGN KEY(plant_id) REFERENCES plants(id),
    FOREIGN KEY(gardener_id) REFERENCES gardeners(id)
);
''')
conn.commit()
N_PLANTS = 2000
N_GARDENERS = 3000
N_SALES = 30000
now = datetime.datetime.utcnow()
print('Inserting plants...', N_PLANTS)
for i in range(1, N_PLANTS+1):
    name = f"Planta {i}"
    species = random.choice(['Rosa','Tulipán','Helecho','Suculenta','Cactus','Orquídea'])
    price = round(random.random()*30 + 1,2)
    stock = random.randint(0,200)
    planting_date = (now - datetime.timedelta(days=random.randint(0, 365*2))).date().isoformat()
    cur.execute('INSERT INTO plants (name, species, price, stock, planting_date) VALUES (?,?,?,?,?)',
                (name, species, price, stock, planting_date))
    if i%500==0:
        conn.commit()
print('Inserting gardeners...', N_GARDENERS)
for i in range(1, N_GARDENERS+1):
    cur.execute('INSERT INTO gardeners (name, cedula) VALUES (?,?)',
                (f'Jardinero {i}', str(10000000 + i)))
    if i%1000==0:
        conn.commit()
print('Inserting plant_sales...', N_SALES)
for i in range(1, N_SALES+1):
    plant_id = random.randint(1, N_PLANTS)
    gardener_id = random.randint(1, N_GARDENERS)
    quantity = random.randint(1,5)
    cur.execute('SELECT price FROM plants WHERE id=?', (plant_id,))
    price = cur.fetchone()[0]
    total = round(price * quantity,2)
    created_at = (now - datetime.timedelta(seconds=random.randint(0, 60*60*24*365))).isoformat()
    cur.execute('INSERT INTO plant_sales (plant_id, gardener_id, quantity, total, created_at) VALUES (?,?,?,?,?)',
                (plant_id, gardener_id, quantity, total, created_at))
    if i%5000==0:
        conn.commit()
conn.commit()
conn.close()
print('DB created as', DB)
