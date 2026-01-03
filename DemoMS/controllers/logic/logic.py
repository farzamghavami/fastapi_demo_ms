from typing import List

from ..models.income_models import NoteCreate, NoteUpdate
from ..models.outcome_models import NoteOut, NoteSummary, ShortNoteOut
from ...data.implements import NoteDataLayer


class NoteLogic:
    """Application-facing note operations wrapping the data layer."""

    def __init__(self) -> None:
        self.note_dl = NoteDataLayer()

    async def create_note(self, note_in: NoteCreate) -> ShortNoteOut:
        """Validate input, insert, and return short representation."""
        payload = note_in.model_dump()
        inserted_id = await self.note_dl.insert(payload)
        return ShortNoteOut(id=inserted_id)

    async def list_notes(self, limit: int = 20) -> List[NoteOut]:
        """Return recent notes sorted by creation time (desc)."""
        docs = await self.note_dl.find(sort=[("created_at", -1)], limit=limit)
        return docs

    async def get_note(self, note_id: str) -> NoteOut | None:
        """Fetch one note by id or None when missing/invalid id."""
        return await self.note_dl.get_by_id(note_id)

    async def update_note(
        self, note_id: str, note_update: NoteUpdate
    ) -> NoteOut | None:
        """Apply partial updates; returns updated note or None."""
        update_data = note_update.model_dump(exclude_none=True)
        return await self.note_dl.update(note_id, update_data)

    async def delete_note(self, note_id: str) -> bool:
        """Delete by id; False means nothing was deleted."""
        return await self.note_dl.delete(note_id)

    async def summarize_notes(self) -> List[NoteSummary]:
        """Return summary docs (content length, timestamps, etc.)."""
        docs = await self.note_dl.get_summary()
        return docs
