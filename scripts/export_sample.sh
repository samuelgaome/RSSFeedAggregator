#!/usr/bin/env bash
set -euo pipefail
python - <<'PY'
from src.rss_agg.models import FeedItem
from src.rss_agg.utils import dedupe_items
items = [
    FeedItem(id="1", title="A", link="#", published=None),
    FeedItem(id="1", title="A-dup", link="#", published=None),
    FeedItem(id="2", title="B", link="#", published=None),
]
print(len(items), len(dedupe_items(items)))
PY
