from fastapi import APIRouter

router = APIRouter(
    prefix="/avatars",
    tags=["Avatars"]
)


@router.get("/{username}")
async def generate_avatar(
    username: str
):

    avatar_url = (
        "https://api.dicebear.com/9.x/"
        f"pixel-art/svg?seed={username}"
    )

    return {
        "success": True,
        "message": "Avatar generated",
        "data": {
            "avatar_url": avatar_url
        }
    }