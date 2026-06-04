from fastapi import HTTPException

from app.models.user import User

from app.repositories.user_repository import (
    UserRepository
)

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)


class AuthService:

    @staticmethod
    async def register(payload):

        existing_user = (
            await UserRepository.get_by_email(
                payload.email
            )
        )

        if existing_user:

            raise HTTPException(
                status_code=400,
                detail="Email already exists"
            )

        user = User(
            full_name=payload.full_name,
            email=payload.email,
            hashed_password=hash_password(
                payload.password
            )
        )

        await UserRepository.create(
            user
        )

        token = create_access_token(
            {
                "sub": str(user.id),
                "email": user.email
            }
        )

        return token

    @staticmethod
    async def login(payload):

        user = (
            await UserRepository.get_by_email(
                payload.email
            )
        )

        if not user:

            raise HTTPException(
                status_code=401,
                detail="Invalid credentials"
            )

        valid_password = (
            verify_password(
                payload.password,
                user.hashed_password
            )
        )

        if not valid_password:

            raise HTTPException(
                status_code=401,
                detail="Invalid credentials"
            )

        return create_access_token(
            {
                "sub": str(user.id),
                "email": user.email
            }
        )