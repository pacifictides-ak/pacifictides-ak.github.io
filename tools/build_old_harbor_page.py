#!/usr/bin/env python3
"""Builder for pages/old-harbor-tides.html (2026-12-27).
This script re-renders the
directory and local-news snippets from the CSVs into the
existing page, leaving tide/forecast blocks to refresh_live_pages.py old-harbor."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from directory_snippets import directory_html, local_news_html
ROOT = Path(__file__).resolve().parent.parent
p = ROOT / "pages/old-harbor-tides.html"
s = p.read_text(encoding="utf-8")
s, k = re.subn(r'[ \t]*<section class="directory" id="local-directory">.*?</section>', lambda m: directory_html("old-harbor", "../"), s, count=1, flags=re.S)
assert k == 1
s, k = re.subn(r'[ \t]*<section class="local-news" id="local-news">.*?</section>', lambda m: local_news_html("old-harbor", "Old Harbor, AK"), s, count=1, flags=re.S)
assert k == 1
p.write_text(s, encoding="utf-8")
print("re-rendered directory/news on pages/old-harbor-tides.html")
