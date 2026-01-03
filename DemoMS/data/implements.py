from datetime import datetime
from typing import Dict, List

from DemoMS import Application as app

from .common import DataLayer
from .entity import NoteBase
from DemoMS.controllers.models.outcome_models import NoteSummary
from DemoMS.core.hydantic import ObjectId


class NoteDataLayer(DataLayer[NoteBase]):
    """Mongo data access for notes, including summaries and CRUD helpers."""

    model = NoteBase

    async def get_by_id(self, note_id: str) -> NoteBase | None:
        """Find a note by id; returns None on missing/invalid ObjectId."""
        try:
            oid = ObjectId(note_id)
        except Exception:
            return None
        doc = await app.db[self.collection].find_one({"_id": oid})  # type: ignore
        return self.to_model(doc) if doc else None  # type: ignore

    async def update(self, note_id: str, data: dict) -> NoteBase | None:
        """Apply partial update and return the fresh document."""
        try:
            oid = ObjectId(note_id)
        except Exception:
            return None
        if not data:
            return await self.get_by_id(note_id)
        await app.db[self.collection].update_one({"_id": oid}, {"$set": data})  # type: ignore
        return await self.get_by_id(note_id)

    async def delete(self, note_id: str) -> bool:
        """Delete a note by id; returns True when a document was removed."""
        try:
            oid = ObjectId(note_id)
        except Exception:
            return False
        result = await app.db[self.collection].delete_one({"_id": oid})  # type: ignore
        return result.deleted_count > 0

    async def get_summary(self) -> List[NoteSummary]:
        pipeline = [
            {"$sort": {"created_at": -1}},
            {"$addFields": {"content_length": {"$strLenCP": "$content"}}},
            {
                "$project": {
                    "_id": 1,
                    "title": 1,
                    "content": 1,
                    "created_at": 1,
                    "content_length": 1,
                }
            },
        ]
        docs = await self.aggregate(pipeline, to_model=False)
        return [NoteSummary.model_validate(doc) for doc in docs]
