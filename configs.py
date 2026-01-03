# from pydantic import BaseSettings
from pydantic_settings import BaseSettings
from typing import Optional
import os
from dotenv import load_dotenv

load_dotenv()


class Development(BaseSettings):
    # *************************** Project Url ****************************************
    DEFAULT_PROJECT_NAME: Optional[str] = os.getenv("DEFAULT_PROJECT_NAME")
    MICROSERVICE_NAME: Optional[str] = os.getenv("MICROSERVICE_NAME")
    MICROSERVICE_NAME_ABBREVIATION: Optional[str] = os.getenv(
        "MICROSERVICE_NAME_ABBREVIATION"
    )

    DEBUG: Optional[bool] = os.getenv("DEBUG")

    # *************************** Data Base ******************************************
    # postgres
    POSTGRES_DB_NAME: Optional[str] = os.getenv("POSTGRES_DB_NAME")
    POSTGRES_USER: Optional[str] = os.getenv("POSTGRES_USER")
    POSTGRES_PASSWORD: Optional[str] = os.getenv("POSTGRES_PASSWORD")
    POSTGRES_HOST: Optional[str] = os.getenv("POSTGRES_HOST")
    POSTGRES_PORT: Optional[int] = os.getenv("POSTGRES_PORT")


    # mongo
    MONGO_DB_NAME: Optional[str] = os.getenv("MONGO_DB_NAME")
    MONGO_USER: Optional[str] = os.getenv("MONGO_USER")
    MONGO_PASSWORD: Optional[str] = os.getenv("MONGO_PASSWORD")
    MONGO_HOST: Optional[str] = os.getenv("MONGO_HOST")
    MONGO_PORT: Optional[str] = os.getenv("MONGO_PORT")
    MONGO_CONNECTION_STRING: Optional[str] = os.getenv("MONGO_CONNECTION_STRING")
    MONGO_COLLECTION_1: Optional[str] = os.getenv("MONGO_COLLECTION_1")

    # redis
    REDIS_HOST: Optional[str] = os.getenv("REDIS_HOST")
    REDIS_PORT: Optional[int] = os.getenv("REDIS_PORT")
    REDIS_DB: Optional[int] = os.getenv("REDIS_DB")  # REDIS_INDEX
    REDIS_PASSWORD: Optional[str] = os.getenv("REDIS_PASSWORD")
    REDIS_MANAGER_MONITORING: Optional[bool] = os.getenv("REDIS_MANAGER_MONITORING")
    REDIS_URLS: Optional[str] = os.getenv("REDIS_URLS")

    # ELASTICSEARCH_DSL
    ELASTICSEARCH_USER: Optional[str] = os.getenv("ELASTICSEARCH_USER")
    ELASTICSEARCH_PASSWORD: Optional[str] = os.getenv("ELASTICSEARCH_PASSWORD")
    ELASTICSEARCH_HOST: Optional[str] = os.getenv("ELASTICSEARCH_HOST")
    ELASTICSEARCH_PORT: Optional[int] = os.getenv("ELASTICSEARCH_PORT")
    ELASTICSEARCH_CA_CERTS: Optional[str] = os.getenv("ELASTICSEARCH_CA_CERTS")
    CONNECTION_STRING: Optional[str] = os.getenv("CONNECTION_STRING")

    # *************************** Celery and Redis ***********************************
    CELERY_BROKER_URL: Optional[str] = os.getenv("CELERY_BROKER_URL")
    CELERY_RESULT_BACKEND: Optional[str] = os.getenv("CELERY_RESULT_BACKEND")
    CELERY_ACCEPT_CONTENT: Optional[str] = os.getenv("CELERY_ACCEPT_CONTENT")
    CELERY_TASK_SERIALIZER: Optional[str] = os.getenv("CELERY_TASK_SERIALIZER")
    CELERY_RESULT_SERIALIZER: Optional[str] = os.getenv("CELERY_RESULT_SERIALIZER")

    # *************************** gRPC ***********************************************
    ADMIN_MICROSERVICE_GRPC_URL: Optional[str] = os.getenv(
        "ADMIN_MICROSERVICE_GRPC_URL"
    )
    AUTHENTICATION_MICROSERVICE_GRPC_URL: Optional[str] = os.getenv(
        "AUTHENTICATION_MICROSERVICE_GRPC_URL"
    )

    GRPC_SERVER_URL: str = os.getenv("GRPC_SERVER_URL")
    GRPC_SERVER_HOST: str = os.getenv("GRPC_SERVER_HOST")
    GRPC_SERVER_PORT: int = os.getenv("GRPC_SERVER_PORT")

    # *************************** External API ***************************************
    # Email
    SEND_SINGLE_EMAIL_BY_SENDGRID_URL: Optional[str] = os.getenv(
        "SEND_SINGLE_EMAIL_BY_SENDGRID_URL"
    )
    SEND_BULK_EMAIL_BY_SENDGRID_URL: Optional[str] = os.getenv(
        "SEND_BULK_EMAIL_BY_SENDGRID_URL"
    )

    # SMS
    SEND_VALIDATION_CODE_BY_KAVENEGAR_URL: Optional[str] = os.getenv(
        "SEND_VALIDATION_CODE_BY_KAVENEGAR_URL"
    )
    SIMPLE_SEND_BY_KAVENEGAR_URL: Optional[str] = os.getenv(
        "SIMPLE_SEND_BY_KAVENEGAR_URL"
    )
    SEND_ARRAY_BY_KAVENEGAR_URL: Optional[str] = os.getenv(
        "SEND_ARRAY_BY_KAVENEGAR_URL"
    )

    # *************************** JWT/OAuth CONFIGS **********************************
    TEMP_PRIVATE_KEY: str = os.getenv("TEMP_PRIVATE_KEY")
    TEMP_PUBLIC_KEY: str = os.getenv("TEMP_PUBLIC_KEY")
    CLIENT_ID: str = os.getenv("CLIENT_ID")
    JWT_ISSUER: str = os.getenv("JWT_ISSUER")
    JWT_ALGORITHM: str = os.getenv("JWT_ALGORITHM")
    AUTHLIB_INSECURE_TRANSPORT: bool = os.getenv("AUTHLIB_INSECURE_TRANSPORT")

    class Config:
        env_file = "./requirements/development.env"
        env_file_encoding = "utf-8"
        extra = "ignore"  # This ignores extra environment variables
