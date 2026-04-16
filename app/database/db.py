import psycopg
from dotenv import load_dotenv
import os
load_dotenv()

def get_db_connection():
    conn = psycopg.connect(
        host="localhost",
        port=5432,
        dbname=os.getenv("dbname"),
        user=os.getenv("user"),
        password=os.getenv("password")
    )
    return conn