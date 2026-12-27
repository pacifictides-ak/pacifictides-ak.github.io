#!/usr/bin/env python3
"""One-off builder for pages/ouzinkie-tides.html (2026-12-26). Writes a skeleton with
tide-tables / current-tables / marine-forecast blocks as placeholders; run
refresh_live_pages.py ouzinkie afterwards to fill them from NOAA/NWS/NDBC."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from directory_snippets import (
    affiliate_html, ads_placeholder_html, directory_html, local_news_html,
    signup_html, sponsor_html, footer_html, nav_html
)

ROOT = Path(__file__).resolve().parent.parent
URL = "https://pacifictides-ak.github.io/pages/ouzinkie-tides.html"
TITLE = "Ouzinkie AK Tides — Spruce Island, Narrow Strait &amp; Ouzinkie Narrows Currents (NOAA 9457287) | Pacific Tides"
DESC = ("Free Ouzinkie, Alaska tide tables from NOAA 9457287 (Spruce Island) and Narrow Strait current predictions (KOD0933), "
        "plus Marmot Bay &amp; Shelikof Strait marine forecasts, Coast Pilot 9 harbor notes, AMHS ferry dock specs, FAA webcams, local news, and a verified marine &amp; shore directory.")

src_page = (ROOT / "pages/port-lions-tides.html").read_text(encoding="utf-8")
others = re.search(r'<section class="other-alaska-ports".*?</section>', src_page, re.S).group(0)
if "ouzinkie-tides.html" not in others:
    others = others.replace(
        '<li><a href="port-lions-tides.html">Port Lions tides</a></li>',
        '<li><a href="port-lions-tides.html">Port Lions tides</a></li>\n        <li><a href="ouzinkie-tides.html">Ouzinkie tides</a></li>'
    )
assert "ouzinkie-tides.html" in others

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
      "name": "Ouzinkie AK Tides — Spruce Island, Narrow Strait & Ouzinkie Narrows Currents (NOAA 9457287) | Pacific Tides",
      "description": "{DESC}",
      "isPartOf": {{ "@id": "https://pacifictides-ak.github.io/#website" }},
      "about": {{ "@id": "{URL}#dataset" }}
    }},
    {{
      "@type": "BreadcrumbList",
      "itemListElement": [
        {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "https://pacifictides-ak.github.io/" }},
        {{ "@type": "ListItem", "position": 2, "name": "Ouzinkie tides", "item": "{URL}" }}
      ]
    }},
    {{
      "@type": "Dataset",
      "@id": "{URL}#dataset",
      "name": "Ouzinkie, Spruce Island AK tide predictions (NOAA 9457287)",
      "description": "High and low tide predictions for Ouzinkie, Spruce Island, Kodiak Island Borough, Alaska (NOAA harmonic reference station 9457287). Informational only; not for navigation.",
      "creator": {{ "@type": "Organization", "name": "NOAA Center for Operational Oceanographic Products and Services (CO-OPS)" }},
      "license": "https://www.commerce.gov/page/license-noaa-data",
      "identifier": "9457287",
      "url": "{URL}",
      "isBasedOn": "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?station=9457287&product=predictions",
      "temporalCoverage": "2026",
      "spatialCoverage": {{
        "@type": "Place",
        "name": "Ouzinkie, Spruce Island, Kodiak Island, Alaska",
        "geo": {{ "@type": "GeoCoordinates", "latitude": 57.9217, "longitude": -152.498 }}
      }},
      "isAccessibleForFree": true
    }}
  ]
}}
  </script>
  <link rel="stylesheet" href="../style.css">
</head>
<body class="port port-ouzinkie">
{nav_html("../")}
  <main class="wrap">
    <p class="crumb"><a href="../index.html">Directory</a> / Kodiak Island / Ouzinkie, AK</p>
    <h1>Ouzinkie tides &mdash; Spruce Island, Narrow Strait &amp; Ouzinkie Narrows</h1>
    <p class="lede">
      High and low tides for the coming week from NOAA station
      <strong>9457287</strong> (Ouzinkie, Spruce Island, AK &mdash; 57.9217, -152.4980; harmonic reference station, great diurnal range <strong>8.90 ft</strong>, mean range <strong>6.93 ft</strong>, mixed tide).
      Times are local (AKST/AKDT). Heights are feet above Mean Lower Low Water (MLLW).
      Set on the west shore of Spruce Island behind Prokoda Island &mdash; about 14 nautical miles northwest of Kodiak across Narrow Strait &mdash; Ouzinkie is an Alutiiq fishing village and Alaska Marine Highway (M/V <em>Tustumena</em>) ferry stop with sharp turns and brisk tidal currents in Ouzinkie Narrows.
    </p>

    <section class="ouzinkie-callout" aria-labelledby="oz-callout-heading" style="background:rgba(14,37,56,.06);border-left:4px solid #1d4968;padding:1rem 1.25rem;margin:1rem 0;border-radius:4px;">
      <h2 id="oz-callout-heading" style="margin-top:0;">At-a-glance harbor &amp; approach facts</h2>
      <ul>
        <li><strong>City Dock / AMHS Ferry Bulkhead (OUZ):</strong> 175-ft open-cell sheet pile bulkhead (built 2012; 2015 south berthing dolphin &amp; catwalk), multi-purpose wharf used by M/V <em>Tustumena</em>; 25-ft max draft. <strong>No fuel, shore power, or water</strong> at the ferry bulkhead (AMHS 2022 report).</li>
        <li><strong>Anchorage (Coast Pilot 9):</strong> Best anchorage in Narrow Strait is in the middle of Ouzinkie Harbor between Prokoda Island and Ouzinkie in 18&ndash;20 fathoms (somewhat exposed to east swell); small craft anchor at the head of the harbor favoring the west side in 5&ndash;10 fathoms.</li>
        <li><strong>Local hazard note (Coast Pilot 9):</strong> Sawed-off pilings with protruding steel spikes lie along the east side of the west L-pier (grid hazard); a foul area lies ~100 ft SW of the pier. The channel north and west of Prokoda Island is ~300 yards wide with sharp turns difficult when current is running.</li>
        <li><strong>Shore services:</strong> No full supermarket, restaurants, or hotel in Ouzinkie. Nearest full marine supply, fuel docks, haul-out, hospital, and provisioning are in <a href="kodiak-tides.html">Kodiak</a> (~14 NM SE by water / ~12 air mi); scheduled flights run via Island Air Service (ADQ&ndash;KOZ).</li>
      </ul>
    </section>

    <figure style="margin:1.25rem 0;background:#0e2538;border-radius:8px;padding:1rem;color:#eaf2f8;" aria-label="Simplified schematic of Ouzinkie Harbor, Spruce Island, Prokoda Island Light 2, Narrow Strait, and KOD0933 current station">
      <svg viewBox="0 0 680 185" width="100%" height="auto" role="img" aria-labelledby="oz-svg-title">
        <title id="oz-svg-title">Schematic diagram: Ouzinkie on Spruce Island, Prokoda Island Light 2, Narrow Strait, and KOD0933</title>
        <rect width="680" height="185" fill="#0e2538" rx="6"/>
        <path d="M0,130 Q140,120 260,135 T520,125 Q610,118 680,128 L680,185 L0,185 Z" fill="#173a55"/>
        <path d="M0,152 Q160,145 340,154 T680,146 L680,185 L0,185 Z" fill="#1d4968"/>
        <!-- Spruce Island north -->
        <path d="M210,10 Q320,2 480,14 Q570,22 630,68 Q560,78 470,66 Q395,58 345,76 Q295,62 245,84 Q205,78 190,46 Z" fill="#3a4d3f"/>
        <text x="415" y="42" fill="#d4e6d8" font-size="11.5" font-family="system-ui,sans-serif" font-weight="700" text-anchor="middle">Spruce Island</text>
        <!-- Kodiak Island south -->
        <path d="M0,158 Q180,146 390,158 Q560,150 680,160 L680,185 L0,185 Z" fill="#465949"/>
        <text x="360" y="176" fill="#d4e6d8" font-size="10.5" font-family="system-ui,sans-serif" text-anchor="middle">Kodiak Island (north shore &middot; ~14 NM SE to City of Kodiak)</text>
        <!-- Ouzinkie Harbor cove -->
        <circle cx="348" cy="70" r="5" fill="#ffd166"/>
        <text x="348" y="57" fill="#ffd166" font-size="11" font-family="system-ui,sans-serif" font-weight="700" text-anchor="middle">Ouzinkie &middot; 9457287</text>
        <text x="348" y="88" fill="#c7dcef" font-size="8.5" font-family="system-ui,sans-serif" text-anchor="middle">City Dock (AMHS OUZ, 175 ft)</text>
        <!-- Prokoda Island -->
        <ellipse cx="342" cy="112" rx="34" ry="12" fill="#415246" stroke="#8bb9d9" stroke-width="0.7"/>
        <text x="342" y="115" fill="#d4e6d8" font-size="8.5" font-family="system-ui,sans-serif" text-anchor="middle">Prokoda I.</text>
        <circle cx="310" cy="114" r="3" fill="#fc8181"/>
        <text x="274" y="128" fill="#feb2b2" font-size="8.5" font-family="system-ui,sans-serif" text-anchor="middle">Light 2 (40 ft)</text>
        <!-- Ouzinkie Point & KOD0933 -->
        <circle cx="215" cy="96" r="4.5" fill="#63b3ed"/>
        <text x="148" y="92" fill="#90cdf4" font-size="10" font-family="system-ui,sans-serif" font-weight="700" text-anchor="middle">KOD0933 (bin 12)</text>
        <text x="148" y="104" fill="#c7dcef" font-size="8.5" font-family="system-ui,sans-serif" text-anchor="middle">Narrow Strait off Ouzinkie Pt</text>
        <text x="148" y="115" fill="#c7dcef" font-size="8" font-family="system-ui,sans-serif" text-anchor="middle">flood 310&deg; / ebb 121&deg;</text>
        <line x1="192" y1="96" x2="210" y2="96" stroke="#63b3ed" stroke-width="1.2"/>
        <!-- Narrow Strait / Narrows labels -->
        <text x="530" y="108" fill="#8bb9d9" font-size="11" font-family="system-ui,sans-serif" font-style="italic" text-anchor="middle">Narrow Strait &rarr; Marmot Bay</text>
        <text x="95" y="142" fill="#8bb9d9" font-size="10" font-family="system-ui,sans-serif" font-style="italic" text-anchor="middle">&larr; Shelikof Strait / Whale Passage</text>
        <text x="16" y="22" fill="#9fb9d0" font-size="9.5" font-family="system-ui,sans-serif">Schematic only &mdash; NOT FOR NAVIGATION. Use official NOAA ENC charts (chart 16594).</text>
      </svg>
    </figure>

    <p class="actions">
      <a class="btn btn-primary" href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9457287" rel="noopener">Official NOAA predictions</a>
      <a class="btn btn-ghost" href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9457287" rel="noopener">Station home</a>
      <a class="btn btn-ghost" href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA chart viewer</a>
      <a class="btn btn-ghost" href="https://www.windy.com/57.9236/-152.5003" rel="noopener">View on Windy</a>
    </p>

    <aside class="notice">
      <strong>Not for navigation. Not official.</strong> We copy the tide times and heights below from NOAA CO-OPS predictions for convenience. Always check
      <a href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9457287" rel="noopener">NOAA Tides &amp; Currents</a>
      and current NOAA charts before you work or play on the water. Pacific Tides is not affiliated with or endorsed by NOAA or the National Weather Service.
    </aside>

{sponsor_html("Ouzinkie, AK", "../")}

    <section class="tide-tables">
    </section>

    <p style="color:var(--muted);font-size:0.9rem;">Tide data: NOAA CO-OPS station 9457287 (Ouzinkie, Spruce Island, AK; harmonic reference station; MHHW 8.76 ft, MHW 7.91 ft, MSL 4.47 ft, MLW 0.98 ft, MLLW -0.15 ft, GT 8.90 ft, MN 6.93 ft). Refreshed with each nightly build; the marine-weather snapshot time below shows the latest fetch.</p>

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
      <p style="color:var(--muted);font-size:0.9rem;">Free, publicly viewable FAA WeatherCams covering Ouzinkie (listed on the FAA Alaska map with N/E/SE/NW views) and the immediate Kodiak / Port Lions aviation corridor (link only &mdash; images belong to their owners and are not embedded or rehosted):</p>
      <ul class="news-list">
        <li><a href="https://weathercams.faa.gov/" rel="noopener">FAA WeatherCams &mdash; Alaska map (search &ldquo;Ouzinkie&rdquo; for N/E/SE/NW airport views)</a> (free public aviation weather cameras; link only)</li>
        <li><a href="https://weathercams.faa.gov/cameras/state/AK/cameraSite/233/summary" rel="noopener">FAA WeatherCams &mdash; Port Lions, AK (ORI, site 233)</a> (nearby village corridor west across Kizhuyak/Marmot Bay; free public link only)</li>
        <li><a href="https://weathercams.faa.gov/map/-152.4926,57.74712,9/station/PADQ/details/station" rel="noopener">FAA WeatherCams &mdash; Kodiak Airport (PADQ)</a> (regional hub ~12 air mi SE; link only)</li>
        <li><a href="https://weathercams.faa.gov/cameras/state/AK/cameraSite/417/summary" rel="noopener">FAA WeatherCams &mdash; Kodiak camera site summary (site 417)</a> (free public link; not embedded)</li>
      </ul>
      <p class="actions">
        <a class="btn btn-ghost" href="https://www.windy.com/57.9236/-152.5003" rel="noopener">View on Windy</a>
        <a class="btn btn-ghost" href="https://www.weather.gov/afc/" rel="noopener">NWS Anchorage</a>
        <a class="btn btn-ghost" href="https://www.ndbc.noaa.gov/" rel="noopener">NOAA NDBC</a>
        <a class="btn btn-ghost" href="https://marine.weather.gov/" rel="noopener">NWS Marine Weather</a>
      </p>
    </section>

    <section id="oz-notes" aria-labelledby="oz-notes-heading">
      <h2 id="oz-notes-heading">Ouzinkie operator, ferry &amp; regulatory notes (official links)</h2>
      <ul class="news-list">
        <li><a href="https://dot.alaska.gov/amhs/comm/old_ouz_ori.shtml" rel="noopener">Alaska Marine Highway System &mdash; Kodiak Island Communities (OUZ / ORI / OLD)</a>: ferry terminal info for Ouzinkie, Port Lions, and Old Harbor.</li>
        <li><a href="https://dot.alaska.gov/project_info/docs/2022_AMHS_sc_report/OUZINKIE.pdf" rel="noopener">Alaska DOT&amp;PF 2022 Ouzinkie Shore Facilities Survey (PDF)</a>: 175-ft sheet pile bulkhead, 2015 dolphin &amp; catwalk, design loads, and City of Ouzinkie contact.</li>
        <li><a href="https://nauticalcharts.noaa.gov/publications/coast-pilot/files/cp9/CPB9_C05_WEB.pdf" rel="noopener">NOAA U.S. Coast Pilot 9, Chapter 5 (PDF)</a>: official Spruce Island, Narrow Strait, Ouzinkie Narrows, Prokoda Island Light 2, anchorage, and west-pier piling hazard notes.</li>
        <li><a href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA ENC chart viewer</a> (we link to NOAA&rsquo;s viewer and do not host charts; paper/raster reference 16594).</li>
        <li><a href="https://www.ouzinkie.com/" rel="noopener">Ouzinkie Native Corporation</a>: ANCSA village corporation news and contact info.</li>
        <li><a href="https://www.flyadq.com/flight-information/destinations/ouzinkie/" rel="noopener">Island Air Service &mdash; Ouzinkie (ADQ&ndash;KOZ)</a>: scheduled flights and air charters between Kodiak and Ouzinkie.</li>
        <li><a href="https://www.adfg.alaska.gov/index.cfm?adfg=commercialbyareakodiak.main" rel="noopener">ADF&amp;G Kodiak commercial fisheries</a> and <a href="https://www.fisheries.noaa.gov/alaska/commercial-fishing/permits-and-licenses-issued-alaska" rel="noopener">NOAA Fisheries Alaska permits &amp; licenses</a>.</li>
        <li><a href="https://www.kodiakleadershipinstitute.org/our-community/ouzinkie/" rel="noopener">Kodiak Archipelago Leadership Institute &mdash; Ouzinkie</a>: community history, Alutiiq heritage, Saint Herman chapel notes, and tribal/city contacts.</li>
      </ul>
    </section>

{directory_html("ouzinkie", "../")}

{local_news_html("ouzinkie", "Ouzinkie, AK")}

{signup_html("Ouzinkie, AK", "../", "ouzinkie")}

{affiliate_html()}
{ads_placeholder_html()}

    {others}

    <section class="sources">
      <h2>Sources</h2>
      <ul>
        <li>NOAA CO-OPS station <a href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9457287" rel="noopener">9457287 &mdash; Ouzinkie, Spruce Island, AK</a> (harmonic reference station; lat 57.9217, lng -152.498; MDAPI verified 2026-12-26)</li>
        <li>NOAA CO-OPS current predictions: <a href="https://tidesandcurrents.noaa.gov/noaacurrents/predictions?id=KOD0933_12" rel="noopener">KOD0933 Narrow Strait, off Ouzinkie Point (bin 12, 12 ft / 3.63 m depth)</a>, Kodiak Island 2009 Current Survey; mean flood 310&deg;, mean ebb 121&deg;; harmonic predictions only, not live observations</li>
        <li>Predictions API: <code>api.tidesandcurrents.noaa.gov/api/prod/datagetter</code> (product=predictions and currents_predictions)</li>
        <li>NOAA U.S. Coast Pilot 9, Chapter 5 (20 Dec 2026 edition): Spruce Island, Narrow Strait, Ouzinkie Narrows, Prokoda Island Light 2, anchorage, pier &amp; piling grid hazard</li>
        <li>Alaska DOT&amp;PF 2022 Ouzinkie Shore Facilities Condition Survey (PDF) &amp; AMHS Kodiak Island Communities page</li>
        <li>NWS coastal waters forecast zones PKZ737 (Marmot Bay), PKZ738 (Shelikof Strait), and PKZ736 (Chiniak Bay) from tgftp.nws.noaa.gov</li>
        <li>NDBC observations: KGXA2 Kodiak Gull Island (MXAK), KMXA2 Kodiak Matson Crane, 46077 Shelikof Strait buoy</li>
        <li>Webcams: FAA WeatherCams Alaska map (Ouzinkie airport views), Port Lions (ORI, site 233), Kodiak Airport (PADQ), and Kodiak camera site 417 &mdash; free public links only, not embedded or rehosted</li>
        <li>Directory: <code>data/businesses.csv</code> rows for port_slug=ouzinkie (local Ouzinkie City Dock, Native Village of Ouzinkie, Ouzinkie Native Corporation, KANA clinic, USPS, AMHS ferry, Island Air Service, plus clearly labeled nearest marine trades, fuel, haul-out, towing, freight, grocery &amp; shore services in Kodiak ~14 NM SE), verified 2026-12-26</li>
      </ul>
    </section>
  </main>
{footer_html("../")}
</body>
</html>
"""
(ROOT / "pages/ouzinkie-tides.html").write_text(page, encoding="utf-8")
print("wrote pages/ouzinkie-tides.html:", len(page), "bytes")
