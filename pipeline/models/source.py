from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import AnyUrl, BaseModel, ConfigDict, Field


SourceType = Literal["official", "github", "learning", "community", "blog", "paper"]


class SourceRecord(BaseModel):
    model_config = ConfigDict(extra="allow")

    source_id: str
    topic: str
    title: str
    url: AnyUrl
    source_type: SourceType
    publisher: str = ""
    official: bool = False
    captured_at: datetime
    notes: str = ""


class SourceCollection(BaseModel):
    topic: str
    slug: str
    sources: list[SourceRecord] = Field(default_factory=list)

