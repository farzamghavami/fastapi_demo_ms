from datetime import datetime, timezone
from typing import Generic, List, TypeVar

from DemoMS import Application as app
from DemoMS.core.hydantic import ObjectId
from pydantic import BaseModel
from pymongo.results import InsertOneResult

T = TypeVar("T", bound=BaseModel)


class DataLayer(Generic[T]):
    model: T

    @property
    def collection(self) -> str:
        cfg = getattr(self.model, "model_config", {})
        return cfg.get("collection") or self.model.__name__.lower()

    def to_model(self, data: dict) -> T:
        return self.model.model_validate(data)  # type: ignore

    async def insert(self, data: dict) -> ObjectId:
        doc = self.to_model(data).model_dump(by_alias=True)
        result: InsertOneResult = await app.db[self.collection].insert_one(doc)  # type: ignore
        return result.inserted_id  # type: ignore

    async def insert_many(self, data_list: List[dict]) -> List[ObjectId]:
        docs = [self.to_model(data).model_dump(by_alias=True) for data in data_list]
        result = await app.db[self.collection].insert_many(docs)  # type: ignore
        return list(result.inserted_ids)  # type: ignore

    async def find_one(self, filter: dict | None = None) -> T | None:
        query = filter or {}
        doc = await app.db[self.collection].find_one(query)  # type: ignore
        return self.to_model(doc) if doc else None  # type: ignore

    async def find(
        self,
        filter: dict | None = None,
        *,
        sort: list[tuple[str, int]] | None = None,
        limit: int | None = None,
        skip: int = 0,
    ) -> List[T]:
        query = filter or {}
        cursor = app.db[self.collection].find(query).skip(skip)  # type: ignore
        if sort:
            cursor = cursor.sort(sort)
        if limit is not None:
            cursor = cursor.limit(limit)
        docs = await cursor.to_list(length=limit if limit is not None else None)
        return [self.to_model(doc) for doc in docs]  # type: ignore

    async def aggregate(
        self,
        pipeline: List[dict],
        *,
        to_model: bool = True,
    ) -> List[T] | List[dict]:
        cursor = app.db[self.collection].aggregate(pipeline)  # type: ignore
        docs = await cursor.to_list(length=None)
        if not to_model:
            return docs
        return [self.to_model(doc) for doc in docs]  # type: ignore
