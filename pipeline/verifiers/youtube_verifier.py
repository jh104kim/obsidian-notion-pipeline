from __future__ import annotations

import datetime as dt
import json
import re
import urllib.parse
import urllib.error
import urllib.request

from pipeline.config import youtube_access_token, youtube_api_key
from pipeline.models.quality import YouTubeQuality


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).replace(microsecond=0)


def extract_video_id(url: str) -> str | None:
    parsed = urllib.parse.urlparse(url)
    host = parsed.netloc.lower()
    if "youtu.be" in host:
        return parsed.path.strip("/") or None
    if "youtube.com" in host:
        qs = urllib.parse.parse_qs(parsed.query)
        if qs.get("v"):
            return qs["v"][0]
        match = re.search(r"/(?:shorts|embed)/([^/?#]+)", parsed.path)
        if match:
            return match.group(1)
    return None


def parse_youtube_datetime(value: str | None) -> dt.datetime | None:
    if not value:
        return None
    try:
        return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None


def upload_status(published_at: dt.datetime | None) -> str:
    if not published_at:
        return "unknown_date"
    age_days = (now() - published_at.astimezone(now().tzinfo)).days
    if age_days <= 365:
        return "recent"
    if age_days <= 1095:
        return "acceptable"
    return "old"


def youtube_data_api(video_id: str, timeout_seconds: int) -> tuple[dict | None, str | None]:
    api_key = youtube_api_key()
    access_token = youtube_access_token()
    params = {
        "part": "snippet,statistics,contentDetails,status",
        "id": video_id,
    }
    headers = {"Accept": "application/json", "User-Agent": "obsidian-notion-pipeline"}
    if api_key and api_key.startswith("AIza"):
        params["key"] = api_key
    elif access_token:
        headers["Authorization"] = f"Bearer {access_token}"
    elif api_key:
        # Some local setups provide an OAuth-style token in YOUTUBE_API_KEY.
        headers["Authorization"] = f"Bearer {api_key}"
    else:
        return None, None
    endpoint = "https://www.googleapis.com/youtube/v3/videos?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(endpoint, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=timeout_seconds) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        return None, f"YouTube Data API HTTP {exc.code}: {detail[:240]}"
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        return None, f"YouTube Data API failed: {exc}"
    items = data.get("items") or []
    return (items[0], None) if items else (None, "YouTube Data API returned no video item")


def enrich_youtube_with_api(quality: YouTubeQuality, timeout_seconds: int) -> YouTubeQuality:
    if not quality.video_id:
        return quality
    item, error = youtube_data_api(quality.video_id, timeout_seconds)
    if not item:
        if error:
            quality.note = f"{quality.note} / {error}"
        return quality
    snippet = item.get("snippet") or {}
    stats = item.get("statistics") or {}
    details = item.get("contentDetails") or {}
    published_at = parse_youtube_datetime(snippet.get("publishedAt"))
    quality.api_checked = True
    quality.title = snippet.get("title") or quality.title
    quality.author_name = snippet.get("channelTitle") or quality.author_name
    quality.channel_title = snippet.get("channelTitle")
    quality.published_at = published_at
    quality.duration = details.get("duration")
    quality.view_count = int(stats["viewCount"]) if stats.get("viewCount", "").isdigit() else None
    quality.like_count = int(stats["likeCount"]) if stats.get("likeCount", "").isdigit() else None
    quality.upload_status = upload_status(published_at)
    quality.note = "YouTube Data API 메타데이터 확인 완료"
    if quality.upload_status == "old":
        quality.note += " / 구버전 기준 가능성 있음"
    return quality


def verify_youtube(url: str, timeout_seconds: int = 10) -> YouTubeQuality:
    video_id = extract_video_id(url)
    endpoint = "https://www.youtube.com/oembed?" + urllib.parse.urlencode({"url": url, "format": "json"})
    try:
        with urllib.request.urlopen(endpoint, timeout=timeout_seconds) as response:
            data = json.loads(response.read().decode("utf-8"))
    except Exception as exc:
        return enrich_youtube_with_api(YouTubeQuality(url=url, video_id=video_id, exists=False, checked_at=now(), error=str(exc)), timeout_seconds)
    return enrich_youtube_with_api(YouTubeQuality(
        url=url,
        video_id=video_id,
        exists=True,
        title=data.get("title"),
        author_name=data.get("author_name"),
        provider_name=data.get("provider_name"),
        checked_at=now(),
        note="oEmbed 확인 완료, 업로드 날짜는 YouTube Data API 없이는 미확인",
    ), timeout_seconds)


def verify_youtube_urls(urls: list[str]) -> list[YouTubeQuality]:
    return [verify_youtube(url) for url in urls]
