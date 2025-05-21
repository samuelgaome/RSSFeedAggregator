from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass(frozen=True)
class FeedItem:
    id: str
    title: str
    link: str
    published: Optional[datetime]
    summary: str = ""
    source: Optional[str] = None
