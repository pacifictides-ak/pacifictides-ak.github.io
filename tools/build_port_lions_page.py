#!/usr/bin/env python3
"""One-off builder for pages/port-lions-tides.html (2026-12-25). Writes a skeleton with
tide-tables / current-tables / marine-forecast blocks as placeholders; run
refresh_live_pages.py port-lions afterwards to fill them from NOAA/NWS/NDBC."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from directory_snippets import (
    affiliate_html, ads_placeholder_html, directory_html, local_news_html,
    signup_html, sponsor_html, footer_html, nav_html
)

ROOT = Path(__file__).resolve().parent.parent
URL = "https://pacifictides-ak.github.io/pages/port-lions-tides.html"
TITLE = "Port Lions AK Tides — Settler Cove, Kizhuyak Bay &amp; Shag Rocks Currents (NOAA 9457391) | Pacific Tides"
DESC = ("Free Port Lions, Alaska tide tables from NOAA 9457391 and Shag Rocks current predictions (KOD0932), "
        "plus Marmot Bay &amp; Shelikof Strait marine forecasts, Coast Pilot 9 harbor/pilotage notes, FAA webcams, local news, and a verified marine &amp; shore directory.")

src_page = (ROOT / "pages/port-mackenzie-tides.html").read_text(encoding="utf-8")
others = re.search(r'<section class="other-alaska-ports".*?</section>', src_page, re.S).group(0)
if "port-lions-tides.html" not in others:
    others = others.replace(
        '<li><a href="kodiak-tides.html">Kodiak tides</a></li>',
        '<li><a href="kodiak-tides.html">Kodiak tides</a></li>\n        <li><a href="port-lions-tides.html">Port Lions tides</a></li>'
    )
assert "port-lions-tides.html" in others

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
  <meta property="og:image" content="https://pacifictides-ak.github.io/assets/ports/port-lions/mv-tustumena-2018-ccbysa.jpg" />
  <meta name="twitter:card" content="summary_large_image" />
  <script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@graph": [
    {{
      "@type": "WebPage",
      "@id": "{URL}#webpage",
      "url": "{URL}",
      "name": "Port Lions AK Tides — Settler Cove, Kizhuyak Bay & Shag Rocks Currents (NOAA 9457391) | Pacific Tides",
      "description": "{DESC}",
      "isPartOf": {{ "@id": "https://pacifictides-ak.github.io/#website" }},
      "about": {{ "@id": "{URL}#dataset" }}
    }},
    {{
      "@type": "BreadcrumbList",
      "itemListElement": [
        {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "https://pacifictides-ak.github.io/" }},
        {{ "@type": "ListItem", "position": 2, "name": "Port Lions tides", "item": "{URL}" }}
      ]
    }},
    {{
      "@type": "Dataset",
      "@id": "{URL}#dataset",
      "name": "Port Lions AK tide predictions (NOAA 9457391)",
      "description": "High and low tide predictions for Port Lions, Settler Cove / Kizhuyak Bay, Kodiak Island, Alaska (NOAA harmonic reference station 9457391). Informational only; not for navigation.",
      "creator": {{ "@type": "Organization", "name": "NOAA Center for Operational Oceanographic Products and Services (CO-OPS)" }},
      "license": "https://www.commerce.gov/page/license-noaa-data",
      "identifier": "9457391",
      "url": "{URL}",
      "isBasedOn": "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?station=9457391&product=predictions",
      "temporalCoverage": "2026",
      "spatialCoverage": {{
        "@type": "Place",
        "name": "Port Lions, Kodiak Island, Alaska",
        "geo": {{ "@type": "GeoCoordinates", "latitude": 57.873474, "longitude": -152.86711 }}
      }},
      "isAccessibleForFree": true
    }}
  ]
}}
  </script>
  <link rel="stylesheet" href="../style.css">
</head>
<body class="port port-port-lions">
{nav_html("../")}
  <main class="wrap">
    <p class="crumb"><a href="../index.html">Directory</a> / Kodiak Island / Port Lions, AK</p>
    <h1>Port Lions tides &mdash; Settler Cove, Kizhuyak Bay &amp; AMHS ferry port</h1>
    <p class="lede">
      High and low tides for the coming week from NOAA station
      <strong>9457391</strong> (Port Lions, AK &mdash; 57.8735, -152.8671; harmonic reference station, great diurnal range <strong>9.36 ft</strong>, mean range <strong>7.31 ft</strong>, 2012&ndash;2016 tidal epoch, mixed tide).
      Times are local (AKST/AKDT). Heights are feet above Mean Lower Low Water (MLLW).
      Tucked inside Settler Cove off Kizhuyak Bay on the north coast of Kodiak Island &mdash; about 19 air miles west (48 NM by ferry) of Kodiak &mdash; Port Lions is the second-busiest Southwest Alaska ferry port after Kodiak, served year-round by the M/V <em>Tustumena</em>.
    </p>

    <section class="port-photo-pair" aria-labelledby="pl-photos-heading">
      <p class="port-photo-pair__label" id="pl-photos-heading">1964 origin &amp; the lifeline ferry</p>
      <div class="port-photo-grid">
        <figure class="port-photo port-photo--historic">
          <p class="port-photo__era">Historic (1964 event)</p>
          <img
            src="../assets/ports/kodiak/kodiak-downtown-harbor-1964-after-usgs-web.jpg"
            alt="Kodiak downtown harbor damage after the 1964 Great Alaska Earthquake and tsunami"
            loading="lazy" decoding="async" width="1600" height="1100">
          <figcaption class="port-photo__credit">
            Kodiak harbor after the 1964 earthquake &amp; tsunami &mdash; the same disaster that wiped out historic Afognak and Port Wakefield, leading residents to relocate and found Port Lions. U.S. Geological Survey, 1964.
            <span class="port-photo__license port-photo__license--pd">Public domain</span>
          </figcaption>
        </figure>
        <figure class="port-photo port-photo--current port-photo--current-primary">
          <p class="port-photo__era">Current</p>
          <img
            src="../assets/ports/port-lions/mv-tustumena-2018-ccbysa.jpg"
            alt="Alaska Marine Highway System ferry M/V Tustumena arriving at Homer Spit, November 2018"
            loading="lazy" decoding="async" width="960" height="643">
          <figcaption class="port-photo__credit">
            M/V <em>Tustumena</em> (IMO 6421086), the AMHS ferry connecting Port Lions year-round with Kodiak and Homer (shown at Homer Spit, Nov 2018). GRDN711 via Wikimedia Commons.
            <span class="port-photo__license">CC BY-SA 4.0</span>
          </figcaption>
        </figure>
      </div>
    </section>

    <section class="port-callout" aria-labelledby="pl-callout-heading" style="background:var(--card, #f4f7fa);border-left:4px solid var(--accent, #1d5d86);padding:1rem 1.2rem;margin:1.25rem 0;border-radius:6px;">
      <h2 id="pl-callout-heading">Tide, Shag Rocks rip, harbor &amp; provisioning notes</h2>
      <p><strong>14-foot Christmas-week swing &amp; 3.5-kt Shag Rocks ebb.</strong> In NOAA predictions fetched 2026-12-25, Port Lions swings <strong>14.0 ft</strong> across the week from a <strong>&minus;2.23 ft</strong> low on <strong>Friday, December 25, 2026 at 9:11 PM</strong> to a <strong>+11.81 ft</strong> high that afternoon at <strong>2:17 PM</strong>.
      At <strong>Shag Rocks (KOD0932, bin 23, 24 ft depth)</strong> near the east entrance to Whale Passage (~5.8 km NE of Port Lions), predicted current hits <strong>3.49 kt ebb</strong> (120&deg; ESE) on Friday, December 25 at 5:01 PM and <strong>1.22 kt flood</strong> (337&deg; NNW) at 9:25 PM. NOAA Coast Pilot 9 warns that Shag Rocks (0.4 mi SW of Ilkognak Rock Light) uncovers 2&ndash;3 ft and heavy swirls and eddies form in Whale Passage.</p>
      <p><strong>Harbor &amp; City Dock (Coast Pilot 9 &amp; 2022 AMHS report).</strong> The breakwater-protected <strong>Port Lions Small Boat Harbor</strong> (~0.5 mi NE of the village) had 2012 reported depths of 14&ndash;24 ft on the NE approach, 14 ft in the center entrance between the breakwater light and daybeacon, 9&ndash;12 ft along the SW pier, and 12&ndash;16 ft along the center and north piers (moorage for ~80 vessels per Coast Pilot 9; some marina directories cite up to 135 slips &mdash; confirm current space with the City of Port Lions at 907-454-2332).
      Across the causeway at Port Wakefield, the multi-purpose <strong>City Dock / AMHS ferry terminal</strong> (Harbormaster Russell Gunderson, 907-454-2477 per 2022 AMHS report) is a 2014 sheet-pile bulkhead with a 214 ft berthing face and two mooring dolphins (Coast Pilot 9 lists 250 ft outer face, 24 ft alongside, 10 ft deck height). Non-exempt vessels entering Port Wakefield require compulsory pilotage via the <strong>Southwest Alaska Pilots Association</strong> (&ldquo;PORT WAKEFIELD PILOT BOAT&rdquo; on VHF-FM Ch. 16).</p>
      <p><strong>Plan ahead &mdash; no store, no active processor, no travelift.</strong> There is <strong>no road connection</strong> to Kodiak City, <strong>no operating grocery store</strong> in Port Lions (per Port Lions Lodge&rsquo;s current FAQ; residents rely on Kodiak and the ferry), <strong>no active shoreside seafood processor</strong> (the historic Wakefield Cannery on Peregrebni Point burned in March 1975), and <strong>no public shipyard or travelift</strong>. Heavy or oversized cargo uses beach landing craft from Kodiak due to City Dock weight limits. Petro Marine Services barges fuel to City Dock fuel headers; call Kodiak (907-486-3421) to confirm current delivery schedule or marine retail fuel availability.</p>
      <p><strong>1964 origin &amp; local flavor.</strong> Settled after the March 27, 1964 Great Alaska Earthquake and tsunami destroyed the historic villages of Afognak and Port Wakefield, Port Lions was built in Settler Cove with support from Lions Clubs International and named in their honor. The Native Village of Port Lions (Tribal Council) owns and operates Settler&rsquo;s Cove Lodge, and local guides run saltwater halibut/king salmon/lingcod trips across Marmot Bay, Whale Passage, and Shelikof Strait.</p>
    </section>

    <figure style="margin:1.25rem 0;background:#0e2538;border-radius:8px;padding:1rem;color:#eaf2f8;" aria-label="Simplified schematic of Port Lions approaches, Settler Cove, Kizhuyak Bay, and Shag Rocks current station">
      <svg viewBox="0 0 680 175" width="100%" height="auto" role="img" aria-labelledby="pl-svg-title">
        <title id="pl-svg-title">Schematic diagram: Port Lions in Settler Cove, Port Wakefield City Dock, Kizhuyak Bay, and Shag Rocks KOD0932</title>
        <rect width="680" height="175" fill="#0e2538" rx="6"/>
        <path d="M0,120 Q90,95 160,115 T310,125 Q390,130 470,95 L530,75 Q600,60 680,85 L680,175 L0,175 Z" fill="#173a55"/>
        <path d="M0,145 Q130,130 240,140 T480,130 Q580,115 680,128 L680,175 L0,175 Z" fill="#1d4968"/>
        <path d="M0,118 Q65,78 135,98 Q175,112 200,130 L175,148 L0,148 Z" fill="#3a4d3f"/>
        <path d="M245,142 Q278,124 318,136 L345,152 L245,152 Z" fill="#465949"/>
        <path d="M510,56 Q550,42 605,58 L620,76 L495,74 Z" fill="#415246"/>
        <circle cx="152" cy="112" r="5" fill="#ffd166"/>
        <text x="148" y="96" fill="#ffd166" font-size="11" font-family="system-ui,sans-serif" font-weight="700" text-anchor="middle">Port Lions</text>
        <text x="148" y="109" fill="#c7dcef" font-size="9" font-family="system-ui,sans-serif" text-anchor="middle">9457391 · SBH (~80 boats)</text>
        <circle cx="268" cy="128" r="4" fill="#68d391"/>
        <text x="275" y="114" fill="#9ae6b4" font-size="10" font-family="system-ui,sans-serif" text-anchor="middle">City Dock / AMHS</text>
        <text x="275" y="125" fill="#c7dcef" font-size="8.5" font-family="system-ui,sans-serif" text-anchor="middle">Port Wakefield (24 ft)</text>
        <path d="M168,122 Q210,132 256,130" stroke="#cbd5e0" stroke-width="1.5" stroke-dasharray="3,2" fill="none"/>
        <text x="212" y="142" fill="#cbd5e0" font-size="8" font-family="system-ui,sans-serif" text-anchor="middle">causeway</text>
        <text x="415" y="118" fill="#8bb9d9" font-size="11" font-family="system-ui,sans-serif" font-style="italic" text-anchor="middle">Kizhuyak Bay</text>
        <text x="580" y="104" fill="#8bb9d9" font-size="10" font-family="system-ui,sans-serif" font-style="italic" text-anchor="middle">Marmot Bay</text>
        <text x="556" y="45" fill="#a8c3b0" font-size="9.5" font-family="system-ui,sans-serif" text-anchor="middle">Whale Island</text>
        <polygon points="462,62 470,50 478,62" fill="#fc8181"/>
        <text x="462" y="34" fill="#feb2b2" font-size="10" font-family="system-ui,sans-serif" font-weight="700" text-anchor="middle">Shag Rocks · KOD0932</text>
        <text x="462" y="46" fill="#fed7d7" font-size="8.5" font-family="system-ui,sans-serif" text-anchor="middle">uncovers 2–3 ft · peak ebb −3.5 kt</text>
        <path d="M385,72 L440,66" stroke="#fc8181" stroke-width="1.8" marker-end="url(#arr)"/>
        <defs><marker id="arr" markerWidth="6" markerHeight="6" refX="4" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#fc8181"/></marker></defs>
        <text x="16" y="24" fill="#9fb9d0" font-size="10" font-family="system-ui,sans-serif">Schematic only — NOT FOR NAVIGATION. Use official NOAA ENC charts.</text>
        <text x="16" y="164" fill="#9fb9d0" font-size="9" font-family="system-ui,sans-serif">Peregrebni Pt foul shore S of point · Compulsory pilotage VHF 16 for non-exempt vessels at Port Wakefield · ~48 NM by ferry to Kodiak</text>
      </svg>
    </figure>

    <p class="actions">
      <a class="btn btn-primary" href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9457391" rel="noopener">Official NOAA predictions</a>
      <a class="btn btn-ghost" href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9457391" rel="noopener">Station home</a>
      <a class="btn btn-ghost" href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA chart viewer</a>
      <a class="btn btn-ghost" href="https://www.windy.com/57.8735/-152.8671" rel="noopener">View on Windy</a>
    </p>

    <aside class="notice">
      <strong>Not for navigation. Not official.</strong> We copy the tide times and heights below from NOAA CO-OPS predictions for convenience. Always check
      <a href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9457391" rel="noopener">NOAA Tides &amp; Currents</a>
      and current NOAA charts before you work or play on the water. Pacific Tides is not affiliated with or endorsed by NOAA or the National Weather Service.
    </aside>

{sponsor_html("Port Lions, AK", "../")}

    <section class="tide-tables">
    </section>

    <p style="color:var(--muted);font-size:0.9rem;">Tide data: NOAA CO-OPS station 9457391 (Port Lions, AK; harmonic reference station; 2012&ndash;2016 tidal epoch: MHHW 31.18 ft, MHW 30.27 ft, MSL 26.61 ft, MLW 22.97 ft, MLLW 21.82 ft STND, GT 9.36 ft, MN 7.31 ft). Refreshed with each nightly build; the marine-weather snapshot time below shows the latest fetch.</p>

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
      <p style="color:var(--muted);font-size:0.9rem;">These free, publicly viewable FAA WeatherCams cover Port Lions Airport (ORI) and the nearby Kodiak aviation corridor (link only &mdash; images belong to their owners and are not embedded or rehosted):</p>
      <ul class="news-list">
        <li><a href="https://weathercams.faa.gov/cameras/state/AK/cameraSite/233/summary" rel="noopener">FAA WeatherCams &mdash; Port Lions, AK (ORI, site 233)</a> (free public aviation weather cameras &amp; advisory weather; link only)</li>
        <li><a href="https://weathercams.faa.gov/map/-153.51061,57.50554,-150.87389,58.25828/cameraSite/233/details/camera" rel="noopener">FAA WeatherCams &mdash; Port Lions / Kodiak area camera map view</a> (direct map view for ORI site 233; link only)</li>
        <li><a href="https://weathercams.faa.gov/map/-152.4926,57.74712,9/station/PADQ/details/station" rel="noopener">FAA WeatherCams &mdash; Kodiak Airport (PADQ)</a> (nearby regional hub ~19 air mi east; link only)</li>
        <li><a href="https://weathercams.faa.gov/cameras/state/AK/cameraSite/417/summary" rel="noopener">FAA WeatherCams &mdash; Kodiak camera site summary (site 417)</a> (free public link; not embedded)</li>
      </ul>
      <p class="actions">
        <a class="btn btn-ghost" href="https://www.windy.com/57.8735/-152.8671" rel="noopener">View on Windy</a>
        <a class="btn btn-ghost" href="https://www.weather.gov/afc/" rel="noopener">NWS Anchorage</a>
        <a class="btn btn-ghost" href="https://www.ndbc.noaa.gov/" rel="noopener">NOAA NDBC</a>
        <a class="btn btn-ghost" href="https://marine.weather.gov/" rel="noopener">NWS Marine Weather</a>
      </p>
    </section>

    <section id="pl-notes" aria-labelledby="pl-notes-heading">
      <h2 id="pl-notes-heading">Port Lions operator, ferry &amp; regulatory notes (official links)</h2>
      <ul class="news-list">
        <li><a href="https://dot.alaska.gov/amhs/comm/old_ouz_ori.shtml" rel="noopener">Alaska Marine Highway System &mdash; Kodiak Island Communities (ORI / OUZ / OLD)</a>: ferry terminal info for Port Lions, Ouzinkie, and Old Harbor.</li>
        <li><a href="https://dot.alaska.gov/project_info/docs/2022_AMHS_sc_report/PORT%20LIONS.pdf" rel="noopener">Alaska DOT&amp;PF 2022 Port Lions Shore Facilities Survey (PDF)</a>: dock dimensions, 214-ft bulkhead face, mooring dolphins, and harbormaster contact.</li>
        <li><a href="https://nauticalcharts.noaa.gov/publications/coast-pilot/files/cp9/CPB9_C05_WEB.pdf" rel="noopener">NOAA U.S. Coast Pilot 9, Chapter 5 (PDF)</a>: official Kizhuyak Bay, Settler Cove, Port Lions small-boat harbor, Port Wakefield City Dock, Shag Rocks, and pilotage notes.</li>
        <li><a href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA ENC chart viewer</a> (we link to NOAA&rsquo;s viewer and do not host charts).</li>
        <li><a href="https://portlionstribe.net/" rel="noopener">Native Village of Port Lions (Traditional Tribal Council)</a>: community services, Settler&rsquo;s Cove Lodge, and village updates.</li>
        <li><a href="https://www.flyadq.com/flight-information/destinations/port-lions/" rel="noopener">Island Air Service &mdash; Port Lions (ADQ&ndash;ORI)</a>: daily scheduled flights and air charters between Kodiak and Port Lions.</li>
        <li><a href="https://www.adfg.alaska.gov/index.cfm?adfg=commercialbyareakodiak.main" rel="noopener">ADF&amp;G Kodiak commercial fisheries</a> and <a href="https://www.fisheries.noaa.gov/alaska/commercial-fishing/permits-and-licenses-issued-alaska" rel="noopener">NOAA Fisheries Alaska permits &amp; licenses</a>.</li>
        <li><a href="https://explorenorth.com/library/communities/alaska/bl-PortLions.htm" rel="noopener">ExploreNorth &mdash; History of Port Lions</a>: 1964 Afognak tsunami relocation and Wakefield Cannery history.</li>
      </ul>
    </section>

{directory_html("port-lions", "../")}

{local_news_html("port-lions", "Port Lions, AK")}

{signup_html("Port Lions, AK", "../", "port-lions")}

{affiliate_html()}
{ads_placeholder_html()}

    {others}

    <section class="sources">
      <h2>Sources</h2>
      <ul>
        <li>NOAA CO-OPS station <a href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9457391" rel="noopener">9457391 &mdash; Port Lions, AK</a> (harmonic reference station; lat 57.873474, lng -152.86711; 2012&ndash;2016 epoch datums; MDAPI verified 2026-12-25)</li>
        <li>NOAA CO-OPS current predictions: <a href="https://tidesandcurrents.noaa.gov/noaacurrents/predictions?id=KOD0932_23" rel="noopener">KOD0932 Shag Rocks (bin 23, 24 ft depth)</a>, Kodiak Island 2009 Current Survey; harmonic predictions only, not live observations</li>
        <li>Predictions API: <code>api.tidesandcurrents.noaa.gov/api/prod/datagetter</code> (product=predictions and currents_predictions)</li>
        <li>NOAA U.S. Coast Pilot 9, Chapter 5 (20 Dec 2026 edition): Kizhuyak Bay, Settler Cove, Port Lions small-boat harbor, Port Wakefield City Dock, Shag Rocks, pilotage</li>
        <li>Alaska DOT&amp;PF 2022 Port Lions Shore Facilities Condition Survey (PDF) &amp; AMHS Kodiak Island Communities page</li>
        <li>NWS coastal waters forecast zones PKZ737 (Marmot Bay), PKZ738 (Shelikof Strait), and PKZ736 (Chiniak Bay) from tgftp.nws.noaa.gov</li>
        <li>NDBC observations: KGXA2 Kodiak Gull Island (MXAK), KMXA2 Kodiak Matson Crane, 46077 Shelikof Strait buoy</li>
        <li>Webcams: FAA WeatherCams Port Lions (ORI, site 233), Kodiak Airport (PADQ), and Kodiak camera site 417 &mdash; free public links only, not embedded or rehosted</li>
        <li>Photos: U.S. Geological Survey 1964 earthquake photo (public domain, reused from Kodiak page); M/V <em>Tustumena</em> by GRDN711 via Wikimedia Commons (CC BY-SA 4.0)</li>
        <li>Directory: <code>data/businesses.csv</code> rows for port_slug=port-lions (local Port Lions harbor, dock, fuel barge header, pilotage, lodges, charter, clinic, post office, airport, ferry &amp; air service, plus clearly labeled nearest marine trades, fuel, haul-out, towing, freight, grocery &amp; shore services in Kodiak), verified 2026-12-25</li>
      </ul>
    </section>
  </main>
{footer_html("../")}
</body>
</html>
"""
(ROOT / "pages/port-lions-tides.html").write_text(page, encoding="utf-8")
print("wrote pages/port-lions-tides.html:", len(page), "bytes")
