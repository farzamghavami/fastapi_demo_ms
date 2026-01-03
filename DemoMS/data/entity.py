from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict

from DemoMS.core.hydantic import ObjectId


class NoteBase(BaseModel):
    id: ObjectId = Field(default_factory=ObjectId, alias="_id")
    title: str
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str},
        collection="notes",
    )
