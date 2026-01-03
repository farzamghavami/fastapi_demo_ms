from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict
from DemoMS.core.hydantic import ObjectId


class ShortNoteOut(BaseModel):
    id: ObjectId = Field(alias="_id")

    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str},
    )


class NoteOut(BaseModel):
    id: ObjectId = Field(alias="_id")
    title: str
    content: str
    created_at: datetime

    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str},
    )


class NoteSummary(BaseModel):
    id: ObjectId = Field(alias="_id")
    title: str
    content_length: int
    created_at: datetime

    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str},
    )
