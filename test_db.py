import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="koszyk",
    user="postgres",
    password="postgres"
)

cur = conn.cursor()
cur.execute("SELECT 1;")
print(cur.fetchone())

cur.close()
conn.close()