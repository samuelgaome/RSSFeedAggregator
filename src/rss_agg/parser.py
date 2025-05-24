from __future__ import annotations
from typing import Iterable, List
from .models import FeedItem

# Very naive parser that accepts pre-fetched dicts (to avoid network code here)
def parse_entries(entries: Iterable[dict]) -> List[FeedItem]:
    out: List[FeedItem] = []
    for e in entries:
        item = FeedItem(
            id=str(e.get("id") or e.get("guid") or e.get("link") or e.get("title")),
            title=str(e.get("title") or ""),
            link=str(e.get("link") or ""),
            published=None,
            summary=str(e.get("summary") or e.get("description") or ""),
            source=str(e.get("source") or None),
        )
        out.append(item)
    return out
