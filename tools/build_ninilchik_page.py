#!/usr/bin/env python3
"""One-off builder for pages/ninilchik-tides.html (2026-12-17). Writes a skeleton with the
tide-tables / current-tables / marine-forecast blocks as placeholders; run
refresh_live_pages.py ninilchik afterwards to fill them from NOAA/NWS/NDBC. Never invents data."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from directory_snippets import (affiliate_html, ads_placeholder_html, directory_html, local_news_html, signup_html, sponsor_html, footer_html, nav_html)

ROOT = Path(__file__).resolve().parent.parent
URL = "https://pacifictides-ak.github.io/pages/ninilchik-tides.html"
TITLE = "Ninilchik AK Tides — Small Boat Harbor, Deep Creek Beach Launch &amp; Cook Inlet (NOAA 9455653) | Pacific Tides"
DESC = ("Free Ninilchik, Alaska tide tables from NOAA 9455653 and Cook Inlet current predictions (PCT4976), plus Cook Inlet marine forecasts, "
        "half-tide harbor entrance rules (+9 ft MLLW), Deep Creek tractor beach launch info, and a verified marine and shore directory.")

seldovia = (ROOT/"pages/seldovia-tides.html").read_text()
others = re.search(r'<section class="other-alaska-ports".*?</section>', seldovia, re.S).group(0)
others = others.replace('        <li><a href="ninilchik-tides.html">Ninilchik tides</a></li>\n', '')
others = others.replace('        <li><a href="seldovia-tides.html">Seldovia tides</a></li>\n', '        <li><a href="seldovia-tides.html">Seldovia tides</a></li>\n        <li><a href="ninilchik-tides.html">Ninilchik tides</a></li>\n')
assert "ninilchik-tides.html" in others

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
      "name": "Ninilchik AK Tides — Small Boat Harbor, Deep Creek Beach Launch & Cook Inlet (NOAA 9455653) | Pacific Tides",
      "description": "{DESC}",
      "isPartOf": {{ "@id": "https://pacifictides-ak.github.io/#website" }},
      "about": {{ "@id": "{URL}#dataset" }}
    }},
    {{
      "@type": "BreadcrumbList",
      "itemListElement": [
        {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "https://pacifictides-ak.github.io/" }},
        {{ "@type": "ListItem", "position": 2, "name": "Ninilchik tides", "item": "{URL}" }}
      ]
    }},
    {{
      "@type": "Dataset",
      "@id": "{URL}#dataset",
      "name": "Ninilchik AK tide predictions (NOAA 9455653)",
      "description": "High and low tide predictions for Ninilchik, Alaska (Cook Inlet). Informational only; not for navigation.",
      "creator": {{ "@type": "Organization", "name": "NOAA Center for Operational Oceanographic Products and Services (CO-OPS)" }},
      "license": "https://www.commerce.gov/page/license-noaa-data",
      "identifier": "9455653",
      "url": "{URL}",
      "isBasedOn": "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter",
      "spatialCoverage": {{ "@type": "Place", "name": "Ninilchik, Cook Inlet, Alaska",
        "geo": {{ "@type": "GeoCoordinates", "latitude": 60.055, "longitude": -151.682 }} }}
    }}
  ]
}}
  <\/script>
  <link rel="stylesheet" href="../style.css">
</head>
<body class="port port-ninilchik">
{nav_html("../")}
  <main class="wrap">
    <p class="crumb"><a href="../index.html">Directory</a> / Southcentral Alaska / Ninilchik, AK</p>
    <h1>Ninilchik tides — small boat harbor, Deep Creek launch &amp; Cook Inlet</h1>
    <p class="lede">
      High and low tides for the coming week from NOAA station
      <strong>9455653</strong> (Ninilchik, Cook Inlet &mdash; 60.055, -151.682; harmonic station, chart 16661),
      plus Cook Inlet tidal currents from NOAA <strong>PCT4976</strong> (Ninilchik Harbor, northwest of; bin 1 at 20 ft).
      Times are local (AKST/AKDT). Heights are feet above Mean Lower Low Water (MLLW).
      Ninilchik sits on the west side of the Kenai Peninsula along the Sterling Highway, roughly halfway between Kenai/Soldotna and Homer, and is one of Cook Inlet&rsquo;s busiest staging points for halibut and salmon boats.
    </p>

    <section class="ninilchik-callout" aria-labelledby="nin-callout-heading">
      <h2 id="nin-callout-heading">Half-tide harbor, Deep Creek tractor launch &amp; Cook Inlet swing</h2>
      <p><strong>Ninilchik Small Boat Harbor dries on low water (half-tide access only).</strong> Per the U.S. Army Corps of Engineers project specifications,
      the entrance channel (575 ft long, 50 ft wide) is maintained to <strong>+9 ft MLLW</strong> and the small boat basin (400 ft &times; 120 ft) to <strong>+2 ft MLLW</strong>.
      Both the entrance channel and basin go completely dry on lower tides &mdash; vessels need half-tide or higher (+9 ft plus vessel draft and wave clearance) to cross the Ninilchik River mouth safely.
      The basin was designed for 32 vessels at half-tide, though 100 or more boats pack in during peak summer runs.</p>
      <p><strong>Extreme Christmas week tide swing &amp; strong Cook Inlet currents.</strong> In NOAA predictions fetched 2026-12-17,
      the largest drop falls on <strong>Thursday, December 24, 2026</strong>: a <strong>23.3 ft</strong> high at <strong>3:04 PM</strong> followed by a <strong>&minus;5.0 ft</strong> low at <strong>9:47 PM</strong>,
      a <strong>28.3 ft swing</strong> in under seven hours. Offshore at NOAA current station <strong>PCT4976</strong> (Ninilchik Harbor, northwest of),
      flood runs 29&deg; and ebb runs 212&deg;, peaking at a <strong>4.7 kt ebb</strong> on December 25 at 9:36 PM and a <strong>3.2 kt flood</strong> on December 26 at 4:33 AM.</p>
      <p><strong>Deep Creek Beach tractor launch (seasonal, May 1 &ndash; Sep 15).</strong> Two miles south at Deep Creek State Recreation Area,
      Alaska State Parks&rsquo; contracted tractor launch (<a href="https://deepcreekboatlaunch.com/" rel="noopener">Deep Creek Boat Launch</a>, 907-420-6151)
      launches and hauls trailered charter, commercial, and recreational boats directly off the beach ($105 cash / $108 credit; daily hours shift with tides and daylight). Closed in winter; reopens May 1.</p>
      <p><strong>No marine fuel dock or commercial shore plant in town.</strong> There is no floating fuel dock inside Ninilchik Small Boat Harbor;
      fuel is ashore on the Sterling Highway (Three Bears Ninilchik and Chinook Tesoro). Local custom sport-catch processing is available in Ninilchik;
      the nearest commercial seafood plants are on the Sterling Highway in Kenai/Kasilof (~30&ndash;38 mi north) and Homer (~38 mi south).</p>
      <p style="color:var(--muted);font-size:0.9rem;">Computed from NOAA CO-OPS hi/lo and current predictions (fetched 2026-12-17 AKST), USACE Alaska District Ninilchik Harbor project report, Alaska State Parks (DNR), and Deep Creek Boat Launch. Not for navigation. The nightly refresh updates the tables below but not this paragraph&rsquo;s dated figures.</p>
    </section>

    <p class="actions">
      <a class="btn" href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9455653" rel="noopener">Official NOAA predictions</a>
      <a class="btn btn-ghost" href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9455653" rel="noopener">Station home</a>
      <a class="btn btn-ghost" href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA chart viewer</a>
      <a class="btn btn-ghost" href="https://www.windy.com/60.055/-151.682" rel="noopener">View on Windy</a>
    </p>

    <aside class="notice">
      <strong>Not for navigation. Not official.</strong> We copy the tide times and heights below from NOAA CO-OPS predictions for convenience. Always check
      <a href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9455653" rel="noopener">NOAA Tides &amp; Currents</a>
      and current NOAA charts before you work or play on the water. Pacific Tides is not affiliated with or endorsed by NOAA or the National Weather Service.
    </aside>

{sponsor_html("Ninilchik, AK", "../")}

    <section class="tide-tables">
    </section>

    <p style="color:var(--muted);font-size:0.9rem;">Tide data: NOAA CO-OPS station 9455653 (Ninilchik, Cook Inlet), harmonic predictions (hi/lo, MLLW, local standard/daylight time). Refreshed with each nightly build; the marine-weather snapshot time below shows the latest fetch.</p>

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
      <p style="color:var(--muted);font-size:0.9rem;">Ninilchik does not have a free public harbor or FAA WeatherCam site in town. The nearest free public Cook Inlet cameras north and south along the Sterling Highway are linked below (link only, not embedded or rehosted):</p>
      <ul class="news-list">
        <li><a href="https://weathercams.faa.gov/map/-152.56033,59.66072,-149.92911,60.87158/airport/ENA/details/camera/11613" rel="noopener">FAA WeatherCams &mdash; Kenai Municipal (PAEN)</a> (nearest FAA site north, ~38 mi; three views; may be dark in winter; link only)</li>
        <li><a href="https://weathercams.faa.gov/map/-151.12881,59.447587,9/cameraSite/100/summary/camera" rel="noopener">FAA WeatherCams &mdash; Homer (HOM / PAHO)</a> (nearest FAA site south, ~38 mi; Kachemak Bay &amp; Cook Inlet weather; link only)</li>
      </ul>
      <p class="actions">
        <a class="btn btn-ghost" href="https://www.windy.com/60.055/-151.682" rel="noopener">View on Windy</a>
        <a class="btn btn-ghost" href="https://www.weather.gov/afc/" rel="noopener">NWS Anchorage</a>
        <a class="btn btn-ghost" href="https://www.ndbc.noaa.gov/" rel="noopener">NOAA NDBC</a>
        <a class="btn btn-ghost" href="https://marine.weather.gov/" rel="noopener">NWS Marine Weather</a>
      </p>
    </section>

    <section id="ninilchik-notes" aria-labelledby="nin-notes-heading">
      <h2 id="nin-notes-heading">Ninilchik boater notes (official links)</h2>
      <ul class="news-list">
        <li><a href="https://dnr.alaska.gov/parks/aspunits/kenai/ninilsragen.htm" rel="noopener">Alaska State Parks &mdash; Ninilchik State Recreation Area</a>: Ninilchik Beach, River, and View campgrounds, dump station, and boat-launch access.</li>
        <li><a href="https://dnr.alaska.gov/parks/aspunits/kenai/deepcreeksra.htm" rel="noopener">Alaska State Parks &mdash; Deep Creek State Recreation Area</a>: Deep Creek Beach tractor-launch access, 100 campsites, parking &amp; launch fees.</li>
        <li><a href="https://www.poa.usace.army.mil/Portals/34/docs/operations/RH/ninilchik/2019NinilchikHarbor.pdf?ver=2020-04-23-171308-117" rel="noopener">U.S. Army Corps of Engineers &mdash; Ninilchik Harbor project report (PDF)</a>: authorized channel (+9 ft MLLW) and basin (+2 ft MLLW) dimensions and dredging notes.</li>
        <li><a href="https://www.adfg.alaska.gov/index.cfm?adfg=fishingSportByArea.main" rel="noopener">ADF&amp;G sport fishing by area</a> and <a href="https://www.adfg.alaska.gov/index.cfm?adfg=commercialbyareakenai.main" rel="noopener">commercial fisheries, Cook Inlet</a>.</li>
        <li><a href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA ENC chart viewer</a> (chart 16661 area; we link to NOAA&rsquo;s viewer and do not host charts).</li>
      </ul>
    </section>

{directory_html("ninilchik", "../")}

{local_news_html("ninilchik", "Ninilchik, AK")}

{signup_html("Ninilchik, AK", "../", "ninilchik")}

{affiliate_html()}
{ads_placeholder_html()}

    {others}

    <section class="sources">
      <h2>Sources</h2>
      <ul>
        <li>NOAA CO-OPS station <a href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9455653" rel="noopener">9455653 &mdash; Ninilchik, Cook Inlet</a> (harmonic station, gauge 1979&ndash;2011; lat 60.055, lng -151.682; chart 16661; MDAPI verified 2026-12-17)</li>
        <li>NOAA CO-OPS current predictions: <a href="https://tidesandcurrents.noaa.gov/noaacurrents/predictions?id=PCT4976_1" rel="noopener">PCT4976 Ninilchik Harbor, northwest of (bin 1, depth 20 ft)</a>; harmonic predictions only, not live observations</li>
        <li>Predictions API: <code>api.tidesandcurrents.noaa.gov/api/prod/datagetter</code> (product=predictions and currents_predictions)</li>
        <li>NWS coastal waters forecast zones PKZ742 Cook Inlet Kalgin Island to Point Bede and PKZ740 Cook Inlet North of Kalgin Island (zone lookup via api.weather.gov; forecast text from tgftp.nws.noaa.gov)</li>
        <li>NDBC observations: KNXA2 Kenai (Marine Exchange of Alaska), NKTA2 Nikiski (NOAA 9455760), 46108 Lower Cook Inlet buoy (AOOS)</li>
        <li>U.S. Army Corps of Engineers Alaska District Ninilchik Harbor report; Alaska DNR State Parks (<a href="https://dnr.alaska.gov/parks/aspunits/kenai/ninilsragen.htm" rel="noopener">Ninilchik SRA</a> &amp; <a href="https://dnr.alaska.gov/parks/aspunits/kenai/deepcreeksra.htm" rel="noopener">Deep Creek SRA</a>); Deep Creek Boat Launch; Three Bears Alaska; Ninilchik Traditional Council Health Dept; AirNav NIN (checked 2026-12-17)</li>
        <li>Webcams: FAA WeatherCams Kenai (PAEN) and Homer (PAHO), link only</li>
        <li>Directory: <code>data/businesses.csv</code> rows for port_slug=ninilchik, each with its public source URL (verified 2026-12-17)</li>
      </ul>
    </section>
  </main>
{footer_html("../")}
</body>
</html>
"""
(ROOT/"pages/ninilchik-tides.html").write_text(page)
print("wrote pages/ninilchik-tides.html", len(page))
