from uuid import UUID
import bcrypt
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.security import create_jwt, decode_jwt
from src.modules.users.models.user import User
from src.modules.users.models.user_repository import UserRepository


class AuthService:

    def __init__(self, db: AsyncSession, user_repository: UserRepository):
        self.db = db
        self.user_repository = user_repository

    # -------------------------
    # AUTH
    # -------------------------

    async def login(self, username: str, password: str) -> str:
        user = await self.user_repository.get_by_username(username)

        if not user or not self.verify_password(password, user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials"
            )

        return self.generate_token(user)

    # -------------------------
    # JWT
    # -------------------------

    def generate_token(self, user: User) -> str:

        return create_jwt(user)

    def get_payload_from_token(self, token: str) -> dict:
        try:
            return decode_jwt(token)
        except Exception:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired token",
            )

    def get_roles_from_token(self, token: str) -> list[str]:
        payload = self.get_payload_from_token(token)

        roles = payload.get("roles")
        if not roles:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="No roles found"
            )

        return roles

    # -------------------------
    # PASSWORDS
    # -------------------------

    @staticmethod
    def hash_password(password: str) -> bytes:
        return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())

    def verify_password(self, password: str, hashed: bytes) -> bool:
        return bcrypt.checkpw(password.encode("utf-8"), hashed)
