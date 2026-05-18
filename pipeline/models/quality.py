from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import AnyUrl, BaseModel, Field


class LinkQuality(BaseModel):
    url: AnyUrl
    ok: bool
    status: int | None = None
    final_url: str | None = None
    content_type: str | None = None
    elapsed_ms: int | None = None
    error: str | None = None
    checked_at: datetime


class GitHubQuality(BaseModel):
    url: AnyUrl
    owner: str | None = None
    repo: str | None = None
    exists: bool
    head_sha: str | None = None
    api_checked: bool = False
    stars: int | None = None
    forks: int | None = None
    open_issues: int | None = None
    default_branch: str | None = None
    pushed_at: datetime | None = None
    archived: bool | None = None
    latest_release: str | None = None
    license_name: str | None = None
    activity_status: Literal["active", "stale", "archived", "unknown"] = "unknown"
    maintenance_note: str = ""
    checked_at: datetime
    error: str | None = None


class YouTubeQuality(BaseModel):
    url: AnyUrl
    video_id: str | None = None
    exists: bool
    api_checked: bool = False
    title: str | None = None
    author_name: str | None = None
    provider_name: str | None = None
    channel_title: str | None = None
    published_at: datetime | None = None
    duration: str | None = None
    view_count: int | None = None
    like_count: int | None = None
    upload_status: Literal["recent", "acceptable", "old", "unknown_date"] = "unknown_date"
    note: str = "최신성 검토 필요"
    checked_at: datetime
    error: str | None = None


class SourceQualityReport(BaseModel):
    slug: str
    mode: Literal["light", "deep"]
    checked_at: datetime
    links: list[LinkQuality] = Field(default_factory=list)
    github: list[GitHubQuality] = Field(default_factory=list)
    youtube: list[YouTubeQuality] = Field(default_factory=list)
