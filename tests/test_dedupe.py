from src.rss_agg.models import FeedItem
from src.rss_agg.utils import dedupe_items

def test_dedupe_keeps_first():
    items = [
        FeedItem(id="x", title="t1", link="/1", published=None),
        FeedItem(id="x", title="t2", link="/2", published=None),
        FeedItem(id="y", title="t3", link="/3", published=None),
    ]
    out = dedupe_items(items)
    assert [o.title for o in out] == ["t1", "t3"]
