"""Quick check: can this laptop reach the Neon database and see the calls table?

Run from the backend folder:
    uv run python check_db.py

It reads DATABASE_URL from .env and never prints it (it contains your password).
"""

import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv

# .env lives in the project root, one folder up from this file.
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

url = os.getenv("DATABASE_URL")
if not url or "USER:PASSWORD" in url:
    raise SystemExit("DATABASE_URL is missing or still the placeholder in .env")

with psycopg.connect(url, connect_timeout=15) as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT current_database(), version()")
        db, version = cur.fetchone()
        print(f"Connected to database: {db}")
        print(f"Server: {version.split(',')[0]}")

        cur.execute(
            """
            SELECT column_name, data_type
            FROM information_schema.columns
            WHERE table_name = 'calls'
            ORDER BY ordinal_position
            """
        )
        columns = cur.fetchall()
        if not columns:
            raise SystemExit("Connected, but there is no 'calls' table yet.")
        print("calls table columns:")
        for name, dtype in columns:
            print(f"  - {name}: {dtype}")

        cur.execute("SELECT count(*) FROM calls")
        print(f"Rows in calls: {cur.fetchone()[0]}")
