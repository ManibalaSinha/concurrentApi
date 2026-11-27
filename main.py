from fastapi import FastAPI
from app.routes import counter
app = FastAPI(
    title="High Concurrency Task Counter API",
    description="Concurrent counter performance experiment",
    version="1.0")
@app.get("/health")
def health():
    return {"status": "ok"}
app.include_router(
    counter.router,
    prefix="/counter",
    tags=["Counter"])
