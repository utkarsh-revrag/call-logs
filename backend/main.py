import os
from datetime import datetime
from pathlib import Path
import psycopg
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from psycopg.rows import dict_row
from pydantic import BaseModel, Field


load_dotenv(Path(__file__).resolve().parent.parent / ".env")
DATABASE_URL = os.environ["DATABASE_URL"]
ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(",")

app = FastAPI(title="Call Log API")

# Let the React page (a different address) call this API from the browser
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


class CallIn(BaseModel):  # what a POST must contain
    caller: str = Field(min_length=1, max_length=100)
    summary: str = Field(min_length=1, max_length=1000)


class Call(CallIn):  # what we send back
    id: int
    created_at: datetime


def get_conn():
    return psycopg.connect(DATABASE_URL, row_factory=dict_row)

@app.get("/")
def root():
    return {"message":"Call log API. See /docs for the API, /calls for the data.")

@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/calls", response_model=list[Call])
def list_calls():
    with get_conn() as conn:
        return conn.execute(
            "SELECT id, caller, summary, created_at FROM calls ORDER BY created_at DESC"
        ).fetchall()


@app.post("/calls", response_model=Call, status_code=201)
def create_call(call: CallIn):
    with get_conn() as conn:
        return conn.execute(
            "INSERT INTO calls (caller, summary) VALUES (%s, %s) "
            "RETURNING id, caller, summary, created_at",
            (call.caller, call.summary),
        ).fetchone()
