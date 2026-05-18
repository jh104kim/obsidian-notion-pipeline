from __future__ import annotations

import asyncio
import datetime as dt
import time

import aiohttp

from pipeline.models.quality import LinkQuality


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).replace(microsecond=0)


async def _verify_one(session: aiohttp.ClientSession, url: str, semaphore: asyncio.Semaphore) -> LinkQuality:
    async with semaphore:
        started = time.perf_counter()
        try:
            async with session.get(url, allow_redirects=True) as response:
                await response.read()
                elapsed = int((time.perf_counter() - started) * 1000)
                return LinkQuality(
                    url=url,
                    ok=200 <= response.status < 400,
                    status=response.status,
                    final_url=str(response.url),
                    content_type=response.headers.get("content-type"),
                    elapsed_ms=elapsed,
                    checked_at=now(),
                )
        except Exception as exc:
            elapsed = int((time.perf_counter() - started) * 1000)
            return LinkQuality(
                url=url,
                ok=False,
                elapsed_ms=elapsed,
                error=str(exc),
                checked_at=now(),
            )


async def verify_urls_async(urls: list[str], concurrency: int = 10, timeout_seconds: int = 8) -> list[LinkQuality]:
    timeout = aiohttp.ClientTimeout(total=timeout_seconds)
    semaphore = asyncio.Semaphore(concurrency)
    headers = {"User-Agent": "obsidian-notion-pipeline/0.1"}
    async with aiohttp.ClientSession(timeout=timeout, headers=headers) as session:
        tasks = [_verify_one(session, url, semaphore) for url in urls]
        return await asyncio.gather(*tasks)


def verify_urls(urls: list[str], concurrency: int = 10, timeout_seconds: int = 8) -> list[LinkQuality]:
    return asyncio.run(verify_urls_async(urls, concurrency=concurrency, timeout_seconds=timeout_seconds))

