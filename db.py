import psycopg2

DB_CONFIG = {
    "host": "localhost",
    "database": "koszyk",
    "user": "postgres",
    "password": "postgres"
}

def get_connection():
    return psycopg2.connect(**DB_CONFIG)