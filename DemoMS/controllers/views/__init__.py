from fastapi import APIRouter, Depends
from ...core import JWTBearer
from ...core.permissions.checker import PermissionChecker
from ...core.permissions.services import IsAdmin, IsUser
from ... import Application as app

health_router = APIRouter(prefix="/health", tags=["Health"])

public_router = APIRouter(prefix="/demo", tags=["Demo"])

secure_router = APIRouter(
    prefix="/demo",
    tags=["Secure Demo"],
    dependencies=[
        Depends(
            JWTBearer(
                jwt_manager=app.jwt,
                permissions=[],
                authorization_required=False,
            )
        )
    ],
)

admin_router = APIRouter(
    prefix="/demo/admin",
    tags=["Admin Demo"],
    dependencies=[
        # Temporary: admin endpoints run without auth until token fix
        Depends(
            JWTBearer(
                jwt_manager=app.jwt,
                permissions=[],
                authorization_required=False,
            )
        )
    ],
)

from . import view
