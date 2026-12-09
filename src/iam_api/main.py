from fastapi import FastAPI

from iam_api.core.config import get_settings
from iam_api.modules.authentication.router import router as authentication_router

app = FastAPI(
    title=get_settings().app_name,
    version="1.0.0",
)

app.include_router(
    authentication_router,
    prefix="/api/v1",
    )

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": f"{get_settings().app_name} is running...",
    }