from rss_agg.core import parse_feed

SAMPLE = b"""
<rss><channel>
  <item><title>A</title><link>http://a</link></item>
  <item><title>B</title><link>http://b</link></item>
</channel></rss>
"""

def test_parse_two_items():
    out = parse_feed(SAMPLE)
    assert len(out) == 2
    assert out[0]["title"] == "A"

