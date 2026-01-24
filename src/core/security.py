from datetime import datetime, timedelta

from fastapi.security import OAuth2PasswordBearer
import jwt

from src.core.configuration import get_settings
from src.modules.users.models.user import User

login_endpoint = "/login"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl=login_endpoint)


SECRET_KEY = get_settings().security.secret
ALGORITHM = "HS256"


def create_jwt(user: User) -> str:
    payload = {
        "sub": str(user.id),
        "roles": [str(user.role)],
        "iat": datetime.now(),
        "exp": datetime.now() + timedelta(hours=1),
    }

    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token


def decode_jwt(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return payload

    except jwt.ExpiredSignatureError:
        raise Exception("Token expired")

    except jwt.InvalidTokenError:
        raise Exception("Invalid token")
