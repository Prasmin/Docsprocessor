from fastapi import FastAPI

from apps.api.routes.documents import router

app = FastAPI()

app.include_router(router, prefix="/documents", tags=["Documents"])
