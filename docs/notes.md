# Notes

- Deduping based on `id` is simple but in practice we may want to hash `title+link` when `id` is missing.
- No network fetching here to keep the repo light; future idea: optional fetcher using `requests` and `feedparser`.
