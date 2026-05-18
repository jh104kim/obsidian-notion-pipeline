from __future__ import annotations

import datetime as dt
import json
import re
import subprocess
import urllib.error
import urllib.request
from urllib.parse import urlparse

from pipeline.config import github_token
from pipeline.models.quality import GitHubQuality


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).replace(microsecond=0)


def parse_github_repo(url: str) -> tuple[str, str] | None:
    parsed = urlparse(url)
    if parsed.netloc.lower() != "github.com":
        return None
    parts = [part for part in parsed.path.strip("/").split("/") if part]
    if len(parts) < 2:
        return None
    return parts[0], re.sub(r"\.git$", "", parts[1])


def parse_github_datetime(value: str | None) -> dt.datetime | None:
    if not value:
        return None
    try:
        return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None


def activity_status(pushed_at: dt.datetime | None, archived: bool | None) -> str:
    if archived:
        return "archived"
    if not pushed_at:
        return "unknown"
    age_days = (now() - pushed_at.astimezone(now().tzinfo)).days
    if age_days <= 365:
        return "active"
    return "stale"


def github_api_json(path: str, token: str, timeout_seconds: int) -> dict | None:
    request = urllib.request.Request(
        f"https://api.github.com{path}",
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "obsidian-notion-pipeline",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout_seconds) as response:
            return json.loads(response.read().decode("utf-8"))
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        return None


def enrich_github_with_api(quality: GitHubQuality, timeout_seconds: int) -> GitHubQuality:
    token = github_token()
    if not token or not quality.owner or not quality.repo:
        return quality
    repo_data = github_api_json(f"/repos/{quality.owner}/{quality.repo}", token, timeout_seconds)
    if not repo_data:
        quality.api_checked = False
        quality.maintenance_note = (quality.maintenance_note + " / GitHub API 메타데이터 확인 실패").strip(" /")
        return quality
    release_data = github_api_json(f"/repos/{quality.owner}/{quality.repo}/releases/latest", token, timeout_seconds)
    pushed_at = parse_github_datetime(repo_data.get("pushed_at"))
    archived = bool(repo_data.get("archived"))
    quality.api_checked = True
    quality.stars = repo_data.get("stargazers_count")
    quality.forks = repo_data.get("forks_count")
    quality.open_issues = repo_data.get("open_issues_count")
    quality.default_branch = repo_data.get("default_branch")
    quality.pushed_at = pushed_at
    quality.archived = archived
    quality.license_name = (repo_data.get("license") or {}).get("spdx_id") or (repo_data.get("license") or {}).get("name")
    quality.latest_release = release_data.get("tag_name") if release_data else None
    quality.activity_status = activity_status(pushed_at, archived)
    note = "GitHub API 메타데이터 확인 완료"
    if quality.activity_status == "stale":
        note += " / 최근 push 1년 초과 가능성"
    if quality.activity_status == "archived":
        note += " / archived 저장소"
    quality.maintenance_note = note
    return quality


def verify_github_repo(url: str, timeout_seconds: int = 12) -> GitHubQuality:
    parsed = parse_github_repo(url)
    if not parsed:
        return GitHubQuality(url=url, exists=False, checked_at=now(), error="Not a GitHub repository URL")
    owner, repo = parsed
    repo_url = f"https://github.com/{owner}/{repo}.git"
    try:
        proc = subprocess.run(
            ["git", "ls-remote", repo_url, "HEAD"],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=timeout_seconds,
        )
    except Exception as exc:
        return enrich_github_with_api(GitHubQuality(
            url=url,
            owner=owner,
            repo=repo,
            exists=False,
            checked_at=now(),
            error=str(exc),
            maintenance_note="git ls-remote 실행 실패",
        ), timeout_seconds)
    if proc.returncode != 0:
        return enrich_github_with_api(GitHubQuality(
            url=url,
            owner=owner,
            repo=repo,
            exists=False,
            checked_at=now(),
            error=(proc.stderr or proc.stdout).strip(),
            maintenance_note="저장소 접근 실패 또는 삭제 가능성",
        ), timeout_seconds)
    sha = proc.stdout.strip().split()[0] if proc.stdout.strip() else None
    return enrich_github_with_api(GitHubQuality(
        url=url,
        owner=owner,
        repo=repo,
        exists=True,
        head_sha=sha,
        checked_at=now(),
        maintenance_note="git ls-remote 확인 완료, GitHub API 메타데이터는 미확인",
    ), timeout_seconds)


def verify_github_repos(urls: list[str]) -> list[GitHubQuality]:
    return [verify_github_repo(url) for url in urls]
