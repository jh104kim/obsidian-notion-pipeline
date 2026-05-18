from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

from pipeline.models.state import PipelineState, PipelineStepState


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).replace(microsecond=0)


def state_path(run_dir: Path) -> Path:
    return run_dir / ".state.json"


def load_state(run_dir: Path, topic: str, slug: str) -> PipelineState:
    path = state_path(run_dir)
    if path.exists():
        return PipelineState.model_validate_json(path.read_text(encoding="utf-8"))
    timestamp = now()
    return PipelineState(topic=topic, slug=slug, started_at=timestamp, updated_at=timestamp)


def save_state(run_dir: Path, state: PipelineState) -> None:
    run_dir.mkdir(parents=True, exist_ok=True)
    state.updated_at = now()
    state_path(run_dir).write_text(state.model_dump_json(indent=2), encoding="utf-8")


def mark_step(
    run_dir: Path,
    state: PipelineState,
    step: str,
    status: str,
    outputs: list[str] | None = None,
    reason: str | None = None,
    error: str | None = None,
) -> None:
    current = state.steps.get(step, PipelineStepState())
    timestamp = now()
    if status == "running":
        current.started_at = current.started_at or timestamp
    if status in {"success", "failed", "skipped"}:
        current.completed_at = timestamp
    current.status = status  # type: ignore[assignment]
    current.outputs = outputs or current.outputs
    current.reason = reason
    current.error = error
    state.steps[step] = current
    save_state(run_dir, state)


def state_summary(run_dir: Path) -> dict:
    path = state_path(run_dir)
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))

