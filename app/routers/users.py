from fastapi import APIRouter

from app.schemas import ProblemDetails, UserCreate

router = APIRouter(prefix="/users", tags=["users"])


@router.post(
    "/register",
    responses={422: {"model": ProblemDetails}},
)
async def register(user: UserCreate):
    return {"username": user.username, "email": user.email}
