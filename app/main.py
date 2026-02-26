from fastapi import FastAPI
from app.api.process_route import router

app = FastAPI(title="Claim Processor")

app.include_router(router, prefix="/api")