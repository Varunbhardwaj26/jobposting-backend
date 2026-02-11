import os
from fastapi import FastAPI

from app.db import engine
from app.models import Base
from app.routers.jobs import router as job_router
from app.auth import router as auth_router

app = FastAPI()

# ✅ Tests / CI ke time DB init skip
if os.getenv("TESTING") != "1":
    @app.on_event("startup")
    def on_startup():
        Base.metadata.create_all(bind=engine)

app.include_router(
    job_router,
    prefix="/jobs",
    tags=["Jobs"]
)

app.include_router(
    auth_router,
    prefix="/auth",
    tags=["Auth"]
)

@app.get("/")
def root():
    return {"message": "Job Portal API is running"}
