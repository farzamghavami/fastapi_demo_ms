# TODO Authorization Settings : 6.Start. Update this file

from json import JSONEncoder
from typing import Any, Union, List, Callable
from fastapi.security import HTTPBearer
from fastapi import HTTPException, Request
from jwt import decode
from jwt import encode
from jwt.exceptions import ExpiredSignatureError
from jwt.exceptions import DecodeError
from .configs import JWTConfigs
from ..responses import Response
from ..proxies import message
from ..proxies.proxies import SupporterModel, ActorProfile, ActorModel, ActorPermissions
# from ProjectNameMS.core.auth_tools.loaders import SupporterModel, ActorModel, ActorProfile, ActorPermissions  # new_Z


import logging

logger = logging.getLogger(__name__)


class JWTManager:
    """
    `JWTManager is the base class of jwt.`
    """

    def __init__(self, configs: dict):
        self.config = JWTConfigs(
            JWT_ALGORITHM=configs["JWT_ALGORITHM"],
            JWT_SECRET=configs.get("SECRET_KEY", None),
            JWT_PRIVATE_KEY=configs.get("TEMP_PRIVATE_KEY", None),
            JWT_PUBLIC_KEY=configs.get("TEMP_PUBLIC_KEY", None),
            JWT_OPTIONS=configs.get("JWT_OPTIONS", None),
            JWT_KWARGS={
                # "JWT_AUDIENCE": configs["JWT_AUDIENCE"],
                "JWT_AUDIENCE": configs["CLIENT_ID"],  # new_z
                "JWT_ISSUER": configs["JWT_ISSUER"],
            },
        )

    def parse_token(self, token: str) -> str:
        _token: list[str] = token.split(" ")
        bearer, token_value = _token
        if bearer.lower() != "bearer":
            raise HTTPException(detail="Invalid Token", status_code=401)
        return token_value

    def get_data(self, token: str) -> dict:
        try:
            configs: JWTConfigs = self.config
            key = (
                configs.JWT_PUBLIC_KEY if configs.JWT_PUBLIC_KEY else configs.JWT_SECRET
            )
            print(f"-----------------------{key}")

            # Handle audience validation - support both string and array formats
            audience = None
            if configs.JWT_KWARGS:
                client_id = configs.JWT_KWARGS.get("JWT_AUDIENCE", None)
                if client_id:
                    # Support both string and array formats for audience
                    audience = [client_id] if isinstance(client_id, str) else client_id

            issuer = None
            if configs.JWT_KWARGS:
                issuer = configs.JWT_KWARGS.get("JWT_ISSUER", None)

            claim: dict = decode(
                token,
                key=key,  # type: ignore
                algorithms=[configs.JWT_ALGORITHM],
                options=configs.JWT_OPTIONS,
                audience=audience,
                issuer=issuer,
            )
            return claim
        except DecodeError:
            logger.info("Decode error.")
            raise HTTPException(status_code=401, detail="Invalid Token")
        except ExpiredSignatureError:
            logger.info("Expired signature error.")
            raise HTTPException(status_code=401, detail="Expired Token")

    # new_z
    def decode(
            self,
            jwt: str,
            key: str = None,  # type:ignore
            algorithm: str = None,  # type:ignore
            options: dict = None,  # type:ignore
            **kwargs: dict
    ) -> dict:
        """Decoding the income token.

        Args:
            jwt (str): captured jwt.
            key (str, optional): secret key. Defaults to None.
            verify (bool, optional): flag for specifying to ensuring
            validation of income jwt or not. Defaults to None.
            algorithm (str, optional): jwt algorithn. Defaults to None.
            options (dict, optional): jwt various options. Defaults to None.

        Raises:
            HTTPException: 401, Invalid Token.
            HTTPException: 401, Expired Token.

        Returns:
            dict: decoded token.
        """
        self.settings = self.config
        try:
            key: str = (
                self.settings.JWT_SECRET
                if not self.settings.JWT_PUBLIC_KEY
                else self.settings.JWT_PUBLIC_KEY  # type:ignore
            )
            if "Bearer " in jwt:
                jwt = jwt.replace("Bearer ", "")
            return decode(
                jwt,
                key=key,
                algorithms=[self.settings.JWT_ALGORITHM],
                options=self.settings.JWT_OPTIONS,
                # audience=self.settings.JWT_AUDIENCE,
                # issuer=self.settings.JWT_ISSUER,
            )

        except DecodeError:
            raise HTTPException(401, "Invalid Token")

        except ExpiredSignatureError:
            raise HTTPException(401, "Expired Token")


class JWTBearer(HTTPBearer):
    def __init__(
            self,
            jwt_manager: JWTManager,
            auto_error: bool = True,
            permissions: List[Callable] = [],
            authorization_required: bool = True,
    ):
        super().__init__(auto_error=auto_error)
        self.manager = jwt_manager
        self.permissions = (
            permissions if isinstance(permissions, list) else [permissions]
        )
        self.authorization_required = authorization_required

    async def __call__(self, request: Request):
        token: str = request.headers.get("Authorization", None)  # type:ignore
        request.state.user = {}
        user: Union[ActorModel, SupporterModel, dict] = {}
        if token:
            try:
                user = self.get_data(token)
                request.state.user = user
            except HTTPException as error:
                logger.info(error)
                if self.authorization_required:
                    raise error

            except Exception as error:
                logger.info(error)
                if self.authorization_required:
                    raise HTTPException(status_code=401, detail="Invalid Token")

        for permission in self.permissions:
            if callable(permission):
                permission(request)

        # Return the original token credentials for compatibility with HTTPBearer
        from fastapi.security import HTTPAuthorizationCredentials

        if token:
            return HTTPAuthorizationCredentials(scheme="Bearer", credentials=token)
        return None

    def get_data(self, token: str) -> Union[ActorModel, SupporterModel]:
        parsed_token = self.manager.parse_token(token)
        data: dict = self.manager.get_data(parsed_token)
        permissions = data.get("profile", None)
        if permissions is not None:
            return ActorModel(
                sub=data["sub"],
                name=data["name"],
                profile=ActorProfile(
                    email=data["profile"]["email"],
                    phone=data["profile"]["phone"],
                    type=data["profile"]["type"],
                    permissions=ActorPermissions(**data["profile"]["permissions"]),
                ),
            )
        else:
            return SupporterModel(
                sub=data["sub"],
                name=data["name"],
            )

# TODO Authorization Settings : 6.End
