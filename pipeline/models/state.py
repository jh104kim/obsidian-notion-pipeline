from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


StepStatus = Literal["pending", "running", "success", "failed", "skipped"]


class PipelineStepState(BaseModel):
    status: StepStatus = "pending"
    started_at: datetime | None = None
    completed_at: datetime | None = None
    outputs: list[str] = Field(default_factory=list)
    reason: str | None = None
    error: str | None = None


class PipelineState(BaseModel):
    topic: str
    slug: str
    started_at: datetime
    updated_at: datetime
    steps: dict[str, PipelineStepState] = Field(default_factory=dict)

