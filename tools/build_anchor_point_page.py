#!/usr/bin/env python3
"""One-off builder for pages/anchor-point-tides.html (2026-12-18). Writes a skeleton with the
tide-tables / current-tables / marine-forecast blocks as placeholders; run
refresh_live_pages.py anchor-point afterwards to fill them from NOAA/NWS/NDBC. Never invents data."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from directory_snippets import (affiliate_html, ads_placeholder_html, directory_html, local_news_html, signup_html, sponsor_html, footer_html, nav_html)

ROOT = Path(__file__).resolve().parent.parent
URL = "https://pacifictides-ak.github.io/pages/anchor-point-tides.html"
TITLE = "Anchor Point AK Tides — Anchor Point Beach Tractor Launch &amp; Cook Inlet (NOAA 9455606) | Pacific Tides"
DESC = ("Free Anchor Point, Alaska tide tables from NOAA 9455606 and Cook Inlet current predictions (COI1203, west of Anchor Point), plus Cook Inlet and Kachemak Bay marine forecasts, "
        "Anchor River State Recreation Area tractor beach launch info, Alaska Volcano Observatory webcams, and a verified marine and shore directory.")

nin = (ROOT/"pages/ninilchik-tides.html").read_text()
others = re.search(r'<section class="other-alaska-ports".*?</section>', nin, re.S).group(0)
others = others.replace('        <li><a href="anchor-point-tides.html">Anchor Point tides</a></li>\n', '')
assert '        <li><a href="ninilchik-tides.html">Ninilchik tides</a></li>\n' in others
others = others.replace('        <li><a href="ninilchik-tides.html">Ninilchik tides</a></li>\n', '        <li><a href="ninilchik-tides.html">Ninilchik tides</a></li>\n        <li><a href="anchor-point-tides.html">Anchor Point tides</a></li>\n')

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{TITLE}</title>
  <meta name="description" content="{DESC}" />
  <link rel="canonical" href="{URL}" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="Pacific Tides" />
  <meta property="og:title" content="{TITLE}" />
  <meta property="og:description" content="{DESC}" />
  <meta property="og:url" content="{URL}" />
  <meta name="twitter:card" content="summary" />
  <script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@graph": [
    {{
      "@type": "WebPage",
      "@id": "{URL}#webpage",
      "url": "{URL}",
      "name": "Anchor Point AK Tides — Anchor Point Beach Tractor Launch & Cook Inlet (NOAA 9455606) | Pacific Tides",
      "description": "{DESC}",
      "isPartOf": {{ "@id": "https://pacifictides-ak.github.io/#website" }},
      "about": {{ "@id": "{URL}#dataset" }}
    }},
    {{
      "@type": "BreadcrumbList",
      "itemListElement": [
        {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "https://pacifictides-ak.github.io/" }},
        {{ "@type": "ListItem", "position": 2, "name": "Anchor Point tides", "item": "{URL}" }}
      ]
    }},
    {{
      "@type": "Dataset",
      "@id": "{URL}#dataset",
      "name": "Anchor Point AK tide predictions (NOAA 9455606)",
      "description": "High and low tide predictions for Anchor Point, Alaska (Cook Inlet). Informational only; not for navigation.",
      "creator": {{ "@type": "Organization", "name": "NOAA Center for Operational Oceanographic Products and Services (CO-OPS)" }},
      "license": "https://www.commerce.gov/page/license-noaa-data",
      "identifier": "9455606",
      "url": "{URL}",
      "isBasedOn": "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter",
      "spatialCoverage": {{ "@type": "Place", "name": "Anchor Point, Cook Inlet, Alaska",
        "geo": {{ "@type": "GeoCoordinates", "latitude": 59.771973, "longitude": -151.86703 }} }}
    }}
  ]
}}
  <\/script>
  <link rel="stylesheet" href="../style.css">
</head>
<body class="port port-anchor-point">
{nav_html("../")}
  <main class="wrap">
    <p class="crumb"><a href="../index.html">Directory</a> / Southcentral Alaska / Anchor Point, AK</p>
    <h1>Anchor Point tides — beach tractor launch, Anchor River &amp; Cook Inlet</h1>
    <p class="lede">
      High and low tides for the coming week from NOAA station
      <strong>9455606</strong> (Anchor Point, Cook Inlet &mdash; 59.772, -151.867; harmonic station, chart 16645),
      plus Cook Inlet tidal currents from NOAA <strong>COI1203</strong> (Anchor Point, west of; default bin 15 at 12 ft).
      Times are local (AKST/AKDT). Heights are feet above Mean Lower Low Water (MLLW).
      Anchor Point is on the west side of the Kenai Peninsula where the Sterling Highway meets the coast, about 15&ndash;23 miles north of Homer, and is known as the most westerly point on the North American highway system.
      It has no harbor: charter, commercial and private boats launch from Anchor Point Beach at the mouth of the Anchor River.
    </p>

    <section class="anchor-point-callout" aria-labelledby="ap-callout-heading">
      <h2 id="ap-callout-heading">No harbor: tractor beach launch, season dates &amp; Cook Inlet swing</h2>
      <p><strong>Anchor Point has no boat harbor.</strong> Since there is no harbor, boats reach Cook Inlet from the beach.
      At Anchor River State Recreation Area, Alaska State Parks&rsquo; permitted operator, <strong>Anchor Point Boat Launch LLC</strong> (907-399-2686 per DNR), runs the tractor launch and retrieval.
      DNR lists the season as <strong>the last weekend in April to May 15</strong> (6 AM&ndash;6 PM), <strong>May 16 to August 15</strong> (5 AM&ndash;8 PM), and <strong>August 16 to September 5</strong> (6 AM&ndash;5 PM); times can shift with daylight, tides and tournaments. The launch is closed in winter.
      The state boat-launch fee at Anchor River is $15 (Director&rsquo;s Order #340); the tractor operator charges separately. Larger boats use the Ninilchik or Homer harbors.</p>
      <p><strong>Christmas Eve tide swing &amp; offshore currents.</strong> In NOAA predictions fetched 2026-12-18,
      the largest drop falls on <strong>Thursday, December 24, 2026</strong>: a <strong>21.9 ft</strong> high at <strong>2:31 PM</strong> followed by a <strong>&minus;5.1 ft</strong> low at <strong>9:05 PM</strong>,
      a <strong>27.0 ft swing</strong> in about six and a half hours. Offshore at NOAA current station <strong>COI1203</strong> (Anchor Point, west of; 12 ft depth),
      flood runs 358&deg; and ebb runs 182&deg;, peaking at a <strong>4.4 kt flood</strong> on December 24 at 12:54 AM and a <strong>3.6 kt ebb</strong> on December 24 at 7:28 PM.</p>
      <p><strong>No marine fuel dock; fuel and propane are on the highway.</strong> With no harbor there is no floating fuel dock.
      Highway gas and diesel are sold at Essential One (Shoreside Petroleum, 33730 Sterling Hwy, which also lists propane) and Thurmond&rsquo;s Far West Auto (34080 Sterling Hwy).
      Local sport-catch processing is available in Anchor Point (Natures Ventures); the nearest commercial seafood plants are in Homer.</p>
      <p style="color:var(--muted);font-size:0.9rem;">Computed from NOAA CO-OPS hi/lo and current predictions (fetched 2026-12-18 AKST), Alaska DNR State Parks (Anchor River SRA page and Director&rsquo;s Order #340 fee schedule), and Shoreside Petroleum. Not for navigation. The nightly refresh updates the tables below but not this paragraph&rsquo;s dated figures.</p>
    </section>

    <p class="actions">
      <a class="btn" href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9455606" rel="noopener">Official NOAA predictions</a>
      <a class="btn btn-ghost" href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9455606" rel="noopener">Station home</a>
      <a class="btn btn-ghost" href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA chart viewer</a>
      <a class="btn btn-ghost" href="https://www.windy.com/59.772/-151.867" rel="noopener">View on Windy</a>
    </p>

    <aside class="notice">
      <strong>Not for navigation. Not official.</strong> We copy the tide times and heights below from NOAA CO-OPS predictions for convenience. Always check
      <a href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9455606" rel="noopener">NOAA Tides &amp; Currents</a>
      and current NOAA charts before you work or play on the water. Pacific Tides is not affiliated with or endorsed by NOAA or the National Weather Service.
    </aside>

{sponsor_html("Anchor Point, AK", "../")}

    <section class="tide-tables">
    </section>

    <p style="color:var(--muted);font-size:0.9rem;">Tide data: NOAA CO-OPS station 9455606 (Anchor Point, Cook Inlet), harmonic predictions (hi/lo, MLLW, local standard/daylight time). Refreshed with each nightly build; the marine-weather snapshot time below shows the latest fetch.</p>

    <section class="current-tables" id="currents">
    </section>

    <section id="marine-weather">
      <h2>Marine weather &amp; cameras</h2>
      <aside class="notice">
        <strong>Not for navigation.</strong> NWS/NDBC data is for information only. Always check official marine forecasts, warnings, and notices before you go.
        Pacific Tides is not affiliated with or endorsed by NOAA or the National Weather Service.
      </aside>
      <h3>NWS marine forecast — placeholder</h3>
      <h3>Harbor webcams</h3>
      <p style="color:var(--muted);font-size:0.9rem;">Anchor Point has no harbor camera. The Alaska Volcano Observatory (USGS/UAF) keeps free public cameras at Anchor Point looking toward the Cook Inlet volcanoes; the nearest harbor and FAA weather cameras are in Homer, about 15&ndash;23 miles south (link only, not embedded or rehosted):</p>
      <ul class="news-list">
        <li><a href="https://avo.alaska.edu/webcam/view/1065" rel="noopener">Alaska Volcano Observatory webcam &mdash; Anchor Point, west view</a> (toward Cook Inlet and the volcanoes; link only)</li>
        <li><a href="https://avo.alaska.edu/webcam/view/1062" rel="noopener">Alaska Volcano Observatory webcam &mdash; Anchor Point, north view</a> (link only)</li>
        <li><a href="https://avo.alaska.edu/webcam/view/1064" rel="noopener">Alaska Volcano Observatory webcam &mdash; Anchor Point, southeast view</a> (link only)</li>
        <li><a href="https://www.homerwebcams.com/" rel="noopener">Homer Webcams</a> (Homer Harbor &amp; Homer Spit, nearest harbor cameras; link only)</li>
        <li><a href="https://weathercams.faa.gov/map/-151.12881,59.447587,9/cameraSite/100/summary/camera" rel="noopener">FAA WeatherCams &mdash; Homer (HOM / PAHO)</a> (nearest FAA site; Kachemak Bay &amp; Cook Inlet weather; link only)</li>
      </ul>
      <p class="actions">
        <a class="btn btn-ghost" href="https://www.windy.com/59.772/-151.867" rel="noopener">View on Windy</a>
        <a class="btn btn-ghost" href="https://www.weather.gov/afc/" rel="noopener">NWS Anchorage</a>
        <a class="btn btn-ghost" href="https://www.ndbc.noaa.gov/" rel="noopener">NOAA NDBC</a>
        <a class="btn btn-ghost" href="https://marine.weather.gov/" rel="noopener">NWS Marine Weather</a>
      </p>
    </section>

    <section id="anchor-point-notes" aria-labelledby="ap-notes-heading">
      <h2 id="ap-notes-heading">Anchor Point boater notes (official links)</h2>
      <ul class="news-list">
        <li><a href="https://dnr.alaska.gov/parks/aspunits/kenai/anchorpt.htm" rel="noopener">Alaska State Parks &mdash; Anchor River State Recreation Area</a>: beach access, tractor boat launch operator and hours, five campgrounds, toilets and water.</li>
        <li><a href="https://dnr.alaska.gov/parks/asp/dirorder/340fees.pdf" rel="noopener">Alaska State Parks fee schedule (Director&rsquo;s Order #340, PDF)</a>: Anchor River boat launch, camping and parking fees.</li>
        <li><a href="ninilchik-tides.html">Ninilchik tides</a> (Deep Creek tractor beach launch) and <a href="homer-tides.html">Homer tides</a> (nearest harbor south).</li>
        <li><a href="https://www.adfg.alaska.gov/index.cfm?adfg=fishingSportByArea.main" rel="noopener">ADF&amp;G sport fishing by area</a> and <a href="https://www.adfg.alaska.gov/index.cfm?adfg=fishingcommercialbyarea.southcentral" rel="noopener">commercial fisheries, Cook Inlet</a>.</li>
        <li><a href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA ENC chart viewer</a> (chart 16645 area; we link to NOAA&rsquo;s viewer and do not host charts).</li>
      </ul>
    </section>

{directory_html("anchor-point", "../")}

{local_news_html("anchor-point", "Anchor Point, AK")}

{signup_html("Anchor Point, AK", "../", "anchor-point")}

{affiliate_html()}
{ads_placeholder_html()}

    {others}

    <section class="sources">
      <h2>Sources</h2>
      <ul>
        <li>NOAA CO-OPS station <a href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9455606" rel="noopener">9455606 &mdash; Anchor Point, Cook Inlet</a> (harmonic station, gauge 1979&ndash;2009; lat 59.772, lng -151.867; chart 16645; MDAPI verified 2026-12-18)</li>
        <li>NOAA CO-OPS current predictions: <a href="https://tidesandcurrents.noaa.gov/noaacurrents/predictions?id=COI1203_15" rel="noopener">COI1203 Anchor Point, west of (bin 15, depth 12 ft, the NOAA API default)</a>; harmonic predictions only, not live observations</li>
        <li>Predictions API: <code>api.tidesandcurrents.noaa.gov/api/prod/datagetter</code> (product=predictions and currents_predictions)</li>
        <li>NWS coastal waters forecast zones PKZ742 Cook Inlet Kalgin Island to Point Bede and PKZ741 Kachemak Bay (zone lookup via api.weather.gov; forecast text from tgftp.nws.noaa.gov)</li>
        <li>NDBC observations: HMRA2 Homer (Kachemak Bay Reserve), 46108 Lower Cook Inlet buoy (AOOS), HMSA2 Homer Spit (Marine Exchange of Alaska). The Anchor Point Kachemak Bay Reserve station APXA2 last reported on 2026-11-15, so it is not shown.</li>
        <li>Alaska DNR State Parks (<a href="https://dnr.alaska.gov/parks/aspunits/kenai/anchorpt.htm" rel="noopener">Anchor River SRA</a>); Anchor Point Chamber of Commerce 2025 membership directory (archived copy; the chamber domain now redirects elsewhere); Sleepy Bear Cabins Anchor Point amenities list; individual business websites (checked 2026-12-18)</li>
        <li>Webcams: Alaska Volcano Observatory Anchor Point cameras, Homer Webcams, FAA WeatherCams Homer (PAHO), link only</li>
        <li>Directory: <code>data/businesses.csv</code> rows for port_slug=anchor-point, each with its public source URL (verified 2026-12-18)</li>
      </ul>
    </section>
  </main>
{footer_html("../")}
</body>
</html>
"""
(ROOT/"pages/anchor-point-tides.html").write_text(page)
print("wrote pages/anchor-point-tides.html", len(page))
