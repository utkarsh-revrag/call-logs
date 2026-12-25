"""The /calls endpoints."""

from fastapi import APIRouter

from db import get_conn
from schemas import Call, CallIn

router = APIRouter()


@router.get("/calls", response_model=list[Call])
def list_calls():
    with get_conn() as conn:
        return conn.execute(
            "SELECT id, caller, summary, created_at FROM calls ORDER BY created_at DESC"
        ).fetchall()


@router.post("/calls", response_model=Call, status_code=201)
def create_call(call: CallIn):
    with get_conn() as conn:
        return conn.execute(
            "INSERT INTO calls (caller, summary) VALUES (%s, %s) "
            "RETURNING id, caller, summary, created_at",
            (call.caller, call.summary),
        ).fetchone()
