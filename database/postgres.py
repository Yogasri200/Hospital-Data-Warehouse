import psycopg2

DB_CONFIG = {
    "host": "localhost",
    "database": "hospital_dw",
    "user": "postgres",
    "password": "suba2006"
}


def get_connection():
    return psycopg2.connect(**DB_CONFIG)