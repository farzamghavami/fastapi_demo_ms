from pydantic import BaseModel, Field


class NoteCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=120)
    content: str = Field(..., min_length=1, max_length=4000)

    class Config:
        json_schema_extra = {
            "example": {
                "title": "First note",
                "content": "Something to remember",
            }
        }


class NoteUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=120)
    content: str | None = Field(None, min_length=1, max_length=4000)

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Updated title",
                "content": "Revised content",
            }
        }
