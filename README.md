# RSS Feed Aggregator

Personal CLI to fetch a few RSS feeds and dump a compact JSON list to stdout. It does not require any running service.

Usage
- Create `feeds.yaml` (optional) with:
  
  feeds:
    - https://example.com/rss
    - https://another.example.com/feed

- Run:

  scripts/run.sh

Notes
- If `feeds.yaml` is missing or `pyyaml` is not installed, it falls back to a default list.
- Keep output redirected to a file if you want a snapshot.
