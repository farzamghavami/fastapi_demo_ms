"""
    `JWT Plugin is a jwt manager to manage jwt for fastapi.`
"""
from .base import JWTManager
from .helper import token_required
from .configs import JWTConfigs

__all__ = ["JWTManager", "token_required", "JWTConfigs"]
