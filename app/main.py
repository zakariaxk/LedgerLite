from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.db import init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    """ 
    Startup: initialize database schema, app boots from fresh clone
    Shutdown: nothing to clean up
    """
    init_db()
    yield

app = FastAPI(lifespan=lifespan)

# verify service is running and responsive
@app.get("/health")
def health():
    return {"status": "ok"}