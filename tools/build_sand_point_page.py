#!/usr/bin/env python3
"""Builder for pages/sand-point-tides.html (2027-01-01).
This script re-renders the
directory and local-news snippets from the CSVs into the
existing page, leaving tide/forecast blocks to refresh_live_pages.py sand-point."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from directory_snippets import directory_html, local_news_html
ROOT = Path(__file__).resolve().parent.parent
p = ROOT / "pages/sand-point-tides.html"
s = p.read_text(encoding="utf-8")
s, k = re.subn(r'[ \t]*<section class="directory" id="local-directory">.*?</section>', lambda m: directory_html("sand-point", "../"), s, count=1, flags=re.S)
assert k == 1
s, k = re.subn(r'[ \t]*<section class="local-news" id="local-news">.*?</section>', lambda m: local_news_html("sand-point", "Sand Point, AK"), s, count=1, flags=re.S)
assert k == 1
p.write_text(s, encoding="utf-8")
print("re-rendered directory/news on pages/sand-point-tides.html")
