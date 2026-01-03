from typing import final
from fastapi import Request
from .structors import LocalProxy
from .structors import LocalStack
from dataclasses import dataclass
from bson.objectid import ObjectId
from dataclasses import KW_ONLY, dataclass, field
from functools import wraps


@final
class Messages(LocalStack):
    pass


@final
class Requests(LocalStack):
    pass


message_context = Messages()
request_context = Requests()

message: LocalProxy = LocalProxy[Messages](
    message_context, context=False, stackable=True
)
request: Request = LocalProxy[Request](request_context, context=True, stackable=False)


class BaseModel:
    def jsonifier(self) -> dict[str, str]:
        fields: dict[str, BaseModel] = self.__dict__
        row: dict = dict()
        for key, field in fields.items():
            row[key] = field if not isinstance(field, BaseModel) else field.jsonifier()
        return row


@dataclass
class ActorPermissions(BaseModel):
    # TODO: MODIFY FOR YOUR PROJECT
    is_user: bool
    is_admin: bool
    is_university: bool
    is_industry: bool
    is_business: bool


@dataclass
class ActorProfile(BaseModel):
    email: str | None
    phone: str | None
    type: int
    permissions: ActorPermissions


@dataclass
class ActorModel(BaseModel):
    id: int = field(init=False)
    _: KW_ONLY
    sub: str | int
    name: str | None
    profile: ActorProfile

    def __post_init__(self) -> None:
        self.id = int(self.sub)
        self.sub = int(self.sub)
        self.profile.type = int(self.profile.type)


@dataclass
class SupporterModel:
    id: str | int = field(init=False)
    _: KW_ONLY
    sub: str | int
    name: str

    def __post_init__(self) -> None:
        self.id = self.sub
