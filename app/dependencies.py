"""
FastAPI dependency functions injected via Depends().
- get_gym_owner_id: decode JWT from Gymelite, extract gym_owner_id
- get_database: return the shared MongoDB database reference
"""
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError

from app.config import get_settings
from app.db.mongodb import get_db

settings = get_settings()
bearer_scheme = HTTPBearer()


async def get_gym_owner_id(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
) -> str:
    """
    Decode JWT issued by the Gymelite main system.
    Expects a claim  { "gym_owner_id": "<id>", ... }
    Raises 401 if token is invalid or missing the claim.
    """
    token = credentials.credentials
    
    # Development bypass for easy local testing
    if settings.app_env == "development" and token == "gymelite-dev-token":
        return "gym_owner_dev"

    try:
        payload = jwt.decode(
            token,
            settings.jwt_secret_key,
            algorithms=[settings.jwt_algorithm],
        )
        gym_owner_id: str | None = payload.get("gym_owner_id")
        if gym_owner_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token missing gym_owner_id claim",
            )
        return gym_owner_id
    except JWTError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Invalid or expired token: {exc}",
        )


def get_database():
    """Return the shared Motor database instance."""
    return get_db()
