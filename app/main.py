from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="AI Engineering Workflow Assistant"
)

app.include_router(router)