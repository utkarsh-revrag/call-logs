"""Shapes of the data coming in and going out."""

from datetime import datetime

from pydantic import BaseModel, Field


class CallIn(BaseModel):  # what a POST must contain
    caller: str = Field(min_length=1, max_length=100)
    summary: str = Field(min_length=1, max_length=1000)


class Call(CallIn):  # what we send back
    id: int
    created_at: datetime
