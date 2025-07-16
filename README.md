# RSSFeedAggregator

A small, solo-style project to aggregate multiple RSS feeds, deduplicate items, and export them to simple outputs (JSON/Markdown). Built incrementally like a weekend/evening hobby project.

Quick start

- Create a JSON file similar to `samples/minimal.json`.
- Run: `python -m src.rss_agg.cli samples/minimal.json --format md`.
- Outputs a markdown bullet list of deduped items.
