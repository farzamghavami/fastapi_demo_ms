from typing import List
from typing import Callable
from typing import Any
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.middleware.base import RequestResponseEndpoint
from starlette.middleware.base import DispatchFunction
from starlette.types import ASGIApp

from ..proxies.structors import LocalProxy
from ..responses import Response


class ProxyMiddleware(BaseHTTPMiddleware):
    def __init__(
            self,
            app: ASGIApp,
            proxies: List[LocalProxy] = [],
            lookupers: List[Callable[[Request], Any]] = [],
            dispatch: DispatchFunction = None,
    ) -> None:
        """_summary_

        Args:
            app (ASGIApp): ...
            proxies (list[LocalProxy], optional): list of proxies. Defaults to [].
            lookupers (list[Callable[[Request], Any]], optional): list of lookupers
            for proxies. Defaults to [].
            dispatch (DispatchFunction, optional): dispatch function.
            Defaults to None.
        """
        super().__init__(app, dispatch)
        self.proxies: list[LocalProxy] = proxies
        self.lookupers: list[Callable[[Request], Any]] = lookupers

    async def dispatch(
            self, request: Request, call_next: RequestResponseEndpoint
    ) -> Response:
        """dispatch function

        Args:
            request (Request): ...
            call_next (RequestResponseEndpoint): ...

        Returns:
            Response: ...
        """
        for idx, proxy in enumerate(self.proxies):
            lookup = None
            if idx in self.lookupers:
                lookup = self.lookupers[idx](request)
            proxy.start(request, lookup=lookup)
        response = await call_next(request)
        return response


# new_z
from ..jwt import JWTManager, JWTConfigs
from fastapi import HTTPException
from ..proxies import message
from ..proxies import ActorModel as CurrentUser, ActorProfile, ActorPermissions


class AuthorizationMiddleware(BaseHTTPMiddleware):
    def __init__(
            self,
            app: ASGIApp,
            manager: JWTManager,
            configs: dict,
            dispatch: DispatchFunction = None,
    ) -> None:
        """_summary_

        Args:
            app (ASGIApp): ...
            manager (JWTManager): instance
            configs (dict): needed configs
            redis (Redis): ...
            dispatch (DispatchFunction, optional): dispatch function.
            Defaults to None.
        """
        super().__init__(app, dispatch)
        self.configs: dict = configs
        self.manager: JWTManager = manager

    async def dispatch(
            self, request: Request, call_next: RequestResponseEndpoint
    ) -> Response:
        """dispatch function

        Args:
            request (Request): ...
            call_next (RequestResponseEndpoint): ...

        Returns:
            Response: ...
        """
        token: str = request.headers.get("Authorization", None)  # type:ignore
        request.state.user = None
        if token:
            try:
                user = self.get_data(token)
                request.state.user = user
            except HTTPException as error:
                message(error.detail)
                return Response(status_code=error.status_code, content=None)
            except Exception as error:
                message("Invalid Token")
                return Response(status_code=401, content=None)
        response = await call_next(request)
        return response

    def get_data(self, token: str) -> CurrentUser:
        data: dict = self.manager.decode(token)
        return CurrentUser(
            sub=data["sub"],
            name=data["name"],
            profile=ActorProfile(
                email=data["profile"]["email"],
                phone=data["profile"]["phone"],
                type=data["profile"]["type"],
                permissions=ActorPermissions(**data["profile"]["permissions"]),
            ),
        )
