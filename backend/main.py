"""Creates the app and connects its parts."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config import ALLOWED_ORIGINS
from routes.calls import router as calls_router

app = FastAPI(title="Call Log API")

# Let the React page (a different address) call this API from the browser
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

app.include_router(calls_router)


@app.get("/")
def root():
    return {"message": "Call log API. See /docs for the API, /calls for the data."}


@app.get("/health")
def health():
    return {"status": "ok"}
