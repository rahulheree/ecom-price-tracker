from fastapi import FastAPI
from contextlib import asynccontextmanager

import uvicorn
from app.database import create_db_and_tables
from app.api.endpoints import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(router, prefix="/api")

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)