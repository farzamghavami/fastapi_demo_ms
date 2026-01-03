from typing import Any

from DemoMS.core import Response
from DemoMS import Application as root
from . import admin_router, health_router
from ..models.income_models import NoteCreate, NoteUpdate
from ..models.outcome_models import NoteOut, NoteSummary, ShortNoteOut
from ..logic.logic import NoteLogic

note_logic = NoteLogic()


@health_router.get("/", tags=["Health"], response_model=None)
async def health_check() -> Any:
    """Lightweight service/liveness probe; no auth required."""
    return Response(
        data={
            "status": "ok",
            "mongo_connected": root.db is not None,
        }
    )


@admin_router.post("/notes", response_model=ShortNoteOut, tags=["Admin Demo"])
async def add_note(note: NoteCreate) -> Any:
    """Create a note and return only its id."""
    saved = await note_logic.create_note(note)
    return Response(data=saved)


@admin_router.get("/notes", response_model=list[NoteOut], tags=["Admin Demo"])
async def fetch_notes(limit: int = 20) -> Any:
    """List recent notes ordered by creation time (desc)."""
    notes = await note_logic.list_notes(limit=limit)
    return Response(data=notes)


@admin_router.get(
    "/notes/summary", response_model=list[NoteSummary], tags=["Admin Demo"]
)
async def notes_summary() -> Any:
    """Summaries include content length for quick inspection."""
    summaries = await note_logic.summarize_notes()
    return Response(data=summaries)


@admin_router.get(
    "/notes/{note_id}", response_model=NoteOut | None, tags=["Admin Demo"]
)
async def fetch_note(note_id: str) -> Any:
    """Fetch a single note by id; returns 404 message when missing."""
    note = await note_logic.get_note(note_id)
    if not note:
        return Response(data=None, message="Note not found", status_code=404)
    return Response(data=note)


@admin_router.put(
    "/notes/{note_id}", response_model=NoteOut | None, tags=["Admin Demo"]
)
async def replace_note(note_id: str, note: NoteUpdate) -> Any:
    """Update a note partially; still returns 404 message when missing."""
    updated = await note_logic.update_note(note_id, note)
    if not updated:
        return Response(data=None, message="Note not found", status_code=404)
    return Response(data=updated)


@admin_router.delete("/notes/{note_id}", response_model=dict, tags=["Admin Demo"])
async def remove_note(note_id: str) -> Any:
    deleted = await note_logic.delete_note(note_id)
    return Response(data={"deleted": deleted})
