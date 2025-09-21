
from fastapi import FastAPI
import sqlite3
import pandas as pd

app = FastAPI()

DB_PATH = "legalfaq.sqlite"

def query_db(query, params=()):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(query, conn, params=params)
    conn.close()
    return df.to_dict(orient="records")

@app.get("/records")
def get_all_records(limit: int = 50):
    return query_db("SELECT * FROM legalfaq LIMIT ?", (limit,))

@app.get("/record/{row_id}")
def get_record(row_id: int):
    return query_db("SELECT * FROM legalfaq WHERE rowid = ?", (row_id,))

@app.get("/search")
def search_records(column: str, value: str):
    query = f"SELECT * FROM legalfaq WHERE {column} LIKE ? LIMIT 50"
    return query_db(query, (f"%{value}%",))
