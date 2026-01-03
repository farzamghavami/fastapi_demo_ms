from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.openapi.utils import get_openapi

# from pydantic import BaseSettings
from pydantic_settings import BaseSettings
from starlette.exceptions import HTTPException as StarletteHTTPException
from pymongo import MongoClient
from pymongo.database import Database
from .core import BaseResponse, ProxyMiddleware, request, message, Redis, Mongo

# from .core import AuthMiddleware  # new_z
from .core.jwt import JWTManager
from .core.exceptions import base_exception_handler
from .core.exceptions import http_422_error_handler
from .core.exceptions import http_duplicate_error_handler
from .core.exceptions import http_500_error_handler
from .core.exceptions import DuplicateKeyError
from .core.exceptions import HTTPException
from .core.security_schemas import add_security_schemes


class Application:
    app: FastAPI = ...  # type: ignore
    client: MongoClient = ...  # type: ignore
    db: Database = ...  # type: ignore
    config: dict = {}
    redis: Redis = ...  # type: ignore
    jwt: JWTManager = ...  # type: ignore


def create_app(config: BaseSettings) -> FastAPI:
    root = Application

    root.config = config.dict()
    print(f"root.config:{root.config}")
    root.app = FastAPI(
        debug=root.config.get("DEBUG", True),
        default_response_class=BaseResponse,
        swagger_ui_parameters={"displayRequestDuration": True},
    )

    def custom_openapi():
        if root.app.openapi_schema:
            return root.app.openapi_schema
        openapi_schema = get_openapi(
            title=root.config["MICROSERVICE_NAME"],
            description="""
            Change Log
            Version: 1.0.0
            """,
            version="1.0.0",
            routes=root.app.routes,
        )
        openapi_schema = add_security_schemes(root.app, openapi_schema)

        root.app.openapi_schema = openapi_schema
        return root.app.openapi_schema

    root.app.openapi = custom_openapi

    root.jwt = JWTManager(configs=root.config)

    root.app.add_middleware(
        CORSMiddleware,
        allow_origins=root.config.get("ALLOWED_HOSTS", "*"),
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    root.app.add_middleware(
        ProxyMiddleware,
        # AuthMiddleware,  # new_z
        proxies=[request, message],
        lookupers=[lambda request: request],
    )
    root.app.add_exception_handler(HTTPException, base_exception_handler)
    root.app.add_exception_handler(StarletteHTTPException, base_exception_handler)
    root.app.add_exception_handler(RequestValidationError, http_422_error_handler)
    root.app.add_exception_handler(DuplicateKeyError, http_duplicate_error_handler)
    root.app.add_exception_handler(Exception, http_500_error_handler)

    @root.app.on_event("startup")
    async def startup():
        print(root.config["REDIS_URLS"])
        root.redis = Redis(
            address=root.config["REDIS_URLS"],
            password=None,
            # index=root.config["REDIS_INDEX"],
            index=root.config["REDIS_DB"],  # new_z
            ttl=None,
        )

        await root.redis.get_connection()
        await Mongo(root.config).create_connection()
        root.db = Mongo.db  # type: ignore
        root.client = Mongo.client  # type: ignore

    @root.app.on_event("shutdown")
    async def shutdown(): ...

    from .controllers.views import (
        public_router,
        secure_router,
        admin_router,
        health_router,
    )

    root.app.include_router(public_router)
    root.app.include_router(secure_router)
    root.app.include_router(admin_router)
    root.app.include_router(health_router)

    return root.app
