from __future__ import annotations
from typing import Iterable, List, Set
from .models import FeedItem

def dedupe_items(items: Iterable[FeedItem]) -> List[FeedItem]:
    seen: Set[str] = set()
    out: List[FeedItem] = []
    for it in items:
        if it.id in seen:
            continue
        seen.add(it.id)
        out.append(it)
    return out

def head(items: Iterable[FeedItem], n: int) -> List[FeedItem]:
    out: List[FeedItem] = []
    for it in items:
        out.append(it)
        if len(out) >= n:
            break
    return out
