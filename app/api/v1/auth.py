from fastapi import APIRouter

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/register",
    summary="Register User"
)
async def register():

    return {
        "success": True,
        "message": "Register Endpoint"
    }


@router.post(
    "/login",
    summary="Login User"
)
async def login():

    return {
        "success": True,
        "message": "Login Endpoint"
    }