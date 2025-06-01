from __future__ import annotations
from typing import Iterable
from .models import FeedItem
import json


def to_json(items: Iterable[FeedItem]) -> str:
    def _encode(i: FeedItem):
        return {
            "id": i.id,
            "title": i.title,
            "link": i.link,
            "published": i.published.isoformat() if i.published else None,
            "summary": i.summary,
            "source": i.source,
        }
    return json.dumps([_encode(i) for i in items], ensure_ascii=False, indent=2)


def to_markdown(items: Iterable[FeedItem]) -> str:
    lines = ["# Aggregated Feeds"]
    for i in items:
        title = i.title or i.link or i.id
        when = f" ({i.published.isoformat()})" if i.published else ""
        lines.append(f"- [{title}]({i.link}){when}")
    return "\n".join(lines) + "\n"
