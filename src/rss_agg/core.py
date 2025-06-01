import json, pathlib, sys, time
from urllib.request import urlopen
from xml.etree import ElementTree as ET

DEFAULT_FEEDS = [
    "https://hnrss.org/frontpage",
    "https://planetpython.org/rss20.xml",
]

def parse_feed(xml_bytes):
    root = ET.fromstring(xml_bytes)
    items = []
    for item in root.iterfind('.//item'):
        title = (item.findtext('title') or '').strip()
        link = (item.findtext('link') or '').strip()
        if title and link:
            items.append({"title": title, "link": link})
    return items[:20]

def fetch(url, timeout=12):
    with urlopen(url, timeout=timeout) as r:
        return r.read()

def aggregate(argv):
    # Optional: read feeds from a local YAML file if present
    feeds = DEFAULT_FEEDS
    cfg = pathlib.Path('feeds.yaml')
    if cfg.exists():
        try:
            import yaml  # type: ignore
            feeds = [str(u) for u in yaml.safe_load(cfg.read_text()).get('feeds', [])] or DEFAULT_FEEDS
        except Exception:
            # silently fall back; we don't want runtime deps to be strict here
            pass
    out = []
    for u in feeds:
        try:
            data = fetch(u)
            out.append({"feed": u, "items": parse_feed(data)})
        except Exception as e:
            out.append({"feed": u, "error": str(e)})
    sys.stdout.write(json.dumps(out, ensure_ascii=False, indent=2))
    sys.stdout.flush()
    return 0
