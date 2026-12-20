from fastapi import Depends, FastAPI

from iam_api.core.config import get_settings
from iam_api.modules.authentication.router import router as authentication_router
from iam_api.modules.authorization.dependancies import get_current_user
from iam_api.modules.identity.models import User

app = FastAPI(
    title=get_settings().app_name,
    version="1.0.0",
)

app.include_router(
    authentication_router,
    prefix="/api/v1",
    )

current_user_dependency = Depends(get_current_user)

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": f"{get_settings().app_name} is running...",
    }
    
@app.get("/api/v1/me")
def get_me(
    current_user: User = current_user_dependency,
):
    return {
        "id": str(current_user.id),
        "email": current_user.email,
        "full_name": current_user.full_name,
        "phone": current_user.phone,
        "status": current_user.status.value,
    }