#!/usr/bin/env python3
"""One-off builder for pages/saxman-tides.html (2026-12-20). Writes a skeleton with the
tide-tables / current-tables / marine-forecast blocks as placeholders; run
refresh_live_pages.py saxman afterwards to fill them from NOAA/NWS/NDBC. Never invents data."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from directory_snippets import (affiliate_html, ads_placeholder_html, directory_html, local_news_html, signup_html, sponsor_html, footer_html, nav_html)

ROOT = Path(__file__).resolve().parent.parent
URL = "https://pacifictides-ak.github.io/pages/saxman-tides.html"
TITLE = "Saxman AK Tides — Saxman Seaport, Tongass Narrows &amp; Ketchikan (NOAA 9450460) | Pacific Tides"
DESC = ("Free Saxman, Alaska tide tables from NOAA 9450460 (Ketchikan) and Tongass Narrows current predictions off Saxman Spire (PCT2781), plus the NWS Clarence Strait forecast, "
        "the Saxman Landing weather station, FAA WeatherCams Ketchikan, City of Saxman Seaport moorage and launch ramp notes, and a verified marine and shore directory.")

cb = (ROOT/"pages/chenega-bay-tides.html").read_text()
others = re.search(r'<section class="other-alaska-ports".*?</section>', cb, re.S).group(0)
assert '        <li><a href="metlakatla-tides.html">Metlakatla tides</a></li>\n' in others
assert 'saxman-tides.html' not in others
others = others.replace('        <li><a href="metlakatla-tides.html">Metlakatla tides</a></li>\n',
                        '        <li><a href="metlakatla-tides.html">Metlakatla tides</a></li>\n        <li><a href="saxman-tides.html">Saxman tides</a></li>\n')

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
      "name": "Saxman AK Tides — Saxman Seaport, Tongass Narrows & Ketchikan (NOAA 9450460) | Pacific Tides",
      "description": "{DESC}",
      "isPartOf": {{ "@id": "https://pacifictides-ak.github.io/#website" }},
      "about": {{ "@id": "{URL}#dataset" }}
    }},
    {{
      "@type": "BreadcrumbList",
      "itemListElement": [
        {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "https://pacifictides-ak.github.io/" }},
        {{ "@type": "ListItem", "position": 2, "name": "Ketchikan tides", "item": "https://pacifictides-ak.github.io/pages/ketchikan-tides.html" }},
        {{ "@type": "ListItem", "position": 3, "name": "Saxman tides", "item": "{URL}" }}
      ]
    }},
    {{
      "@type": "Dataset",
      "@id": "{URL}#dataset",
      "name": "Saxman AK tide predictions (NOAA 9450460, Ketchikan)",
      "description": "High and low tide predictions for Saxman, Alaska (Saxman Seaport, Tongass Narrows, near Ketchikan). Informational only; not for navigation.",
      "creator": {{ "@type": "Organization", "name": "NOAA Center for Operational Oceanographic Products and Services (CO-OPS)" }},
      "license": "https://www.commerce.gov/page/license-noaa-data",
      "identifier": "9450460",
      "url": "{URL}",
      "isBasedOn": "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter",
      "spatialCoverage": {{ "@type": "Place", "name": "Saxman Seaport, Tongass Narrows, Saxman, Alaska",
        "geo": {{ "@type": "GeoCoordinates", "latitude": 55.331944, "longitude": -131.62611 }} }}
    }}
  ]
}}
  <\/script>
  <link rel="stylesheet" href="../style.css">
</head>
<body class="port port-saxman">
{nav_html("../")}
  <main class="wrap">
    <p class="crumb"><a href="../index.html">Directory</a> / Southeast Alaska / <a href="ketchikan-tides.html">Ketchikan</a> / Saxman, AK</p>
    <h1>Saxman tides — Saxman Seaport, Tongass Narrows &amp; the Ketchikan waterfront</h1>
    <p class="lede">
      High and low tides for the coming week from NOAA station
      <strong>9450460</strong> (Ketchikan &mdash; 55.3319, -131.6261; a harmonic station established in 1918, chart 17430, per NOAA MDAPI), the tide station NOAA lists for Saxman,
      plus tidal currents in Tongass Narrows off Saxman from NOAA <strong>PCT2781</strong> (Saxman Spire, 0.2 mile south of; subordinate to Wrangell Narrows SEA0103).
      Times are local (AKST/AKDT). Heights are feet above Mean Lower Low Water (MLLW).
      Saxman is a Tlingit community on the southwest shore of Revillagigedo Island, on Tongass Narrows. NOAA Coast Pilot 8 puts it about 2 miles southeast of Ketchikan, and the City of Saxman says it is about 2.5 miles south of downtown Ketchikan by South Tongass Highway.
      The city was founded in 1894 by Tlingit families from the Cape Fox and Tongass villages. It is connected to Ketchikan by road, and the Coast Pilot notes the prominent group of totem poles in the center of the settlement.
    </p>

    <section class="saxman-callout" aria-labelledby="sx-callout-heading">
      <h2 id="sx-callout-heading">City seaport moorage &amp; launch ramp, gentle currents off Saxman Spire &amp; the Christmas Eve tide swing</h2>
      <p><strong>Saxman Seaport.</strong> The City of Saxman says the Saxman Seaport on Tongass Narrows offers moorage and a launch ramp for residents and visitors, and asks boaters to call City Hall (907-225-4166) for current openings and rates.
      The city&rsquo;s Seaport Marina Moorage Application Agreement covers stalls for commercial, charter and pleasure vessels; its office-use section shows a rate of $3.10 per foot per month with moorage periods ending August 31 or February 28, and a 10% discount if the whole lease period is paid in advance. Confirm the current rate with City Hall.
      NOAA Coast Pilot 8 (chapter 4, 13 Dec 2026 edition) describes a privately dredged basin about 0.3 mile southeast of Saxman, protected on the south by a breakwater with a private light on its west end, with a row of breasting dolphins on the north side and a reported depth of 10 feet in 2002.
      The Coast Pilot calls it the site of a privately operated barge and rail terminal, with a loading ramp and adjustable bridge at the head of the basin for handling containers to and from barges, three acres of open storage, and a float for small craft. It is reached from Ketchikan by highway.
      A planned Alaska Marine Highway ferry terminal at the Saxman Seaport (South Tongass Highway Ferry Terminal, STIP project 33972) is in design, not built; the Metlakatla ferry still sails from the downtown Ketchikan terminal.</p>
      <p><strong>Currents off Saxman Spire.</strong> At NOAA current station <strong>PCT2781</strong> (Saxman Spire, 0.2 mile south of), the flood sets 320&deg; (northwest, up the Narrows) and the ebb 110&deg;.
      In NOAA predictions fetched 2026-12-20, the strongest currents in the coming week are about <strong>1.0 kt</strong> on the ebb (1.03 kt on Thursday, December 24 at 4:20 PM and 1.04 kt on Friday, December 25 at 5:06 PM) and about <strong>0.9 kt</strong> on the flood.
      The Ketchikan current station (PCT2786), farther up the Narrows, is flood-dominant, with December floods up to about 1.3 kt and ebbs near 0.3 kt. The Coast Pilot notes that currents at Ketchikan do not exceed 1.5 to 2 knots, and that large vessels from the south often use West Channel, west of Pennock Island, across from Saxman.
      Navigation in Tongass Narrows is governed by 33 CFR 162.240.</p>
      <p><strong>Christmas Eve tide swing.</strong> In NOAA predictions fetched 2026-12-20, the largest drop in the coming week falls on <strong>Thursday, December 24, 2026</strong>:
      a <strong>19.1 ft</strong> high at <strong>12:19 PM</strong> followed by a <strong>&minus;3.9 ft</strong> low at <strong>7:00 PM</strong>, a <strong>22.9 ft swing</strong> in under seven hours. Check launch-ramp and float depths before a big minus tide.</p>
      <p><strong>Nearby services.</strong> There is no fuel dock at the Saxman Seaport in the sources we checked, so plan fuel in Ketchikan (Petro Marine South End is near the Coast Guard base, just north of Saxman).
      The Three Bears grocery at 2868 South Tongass Highway, at the seaport, sells groceries, hardware and fishing gear. Ketchikan has the shipyard, processors, chandleries and hospital; see the <a href="ketchikan-tides.html">Ketchikan tides page</a> for the full Ketchikan directory.</p>
      <p style="color:var(--muted);font-size:0.9rem;">Computed from NOAA CO-OPS hi/lo and current predictions (fetched 2026-12-20 AKST), NOAA Coast Pilot 8 chapter 4, the City of Saxman Seaport Rentals and Moorage page and moorage application, Southeast Conference, and Three Bears Alaska. Not for navigation. The nightly refresh updates the tables below but not this paragraph&rsquo;s dated figures.</p>
    </section>

    <p class="actions">
      <a class="btn" href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9450460" rel="noopener">Official NOAA predictions</a>
      <a class="btn btn-ghost" href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9450460" rel="noopener">Station home</a>
      <a class="btn btn-ghost" href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA chart viewer</a>
      <a class="btn btn-ghost" href="https://www.windy.com/55.3183/-131.5956" rel="noopener">View on Windy</a>
    </p>

    <aside class="notice">
      <strong>Not for navigation. Not official.</strong> We copy the tide times and heights below from NOAA CO-OPS predictions for convenience. Always check
      <a href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9450460" rel="noopener">NOAA Tides &amp; Currents</a>
      and current NOAA charts before you work or play on the water. Pacific Tides is not affiliated with or endorsed by NOAA or the National Weather Service.
    </aside>

{sponsor_html("Saxman, AK", "../")}

    <section class="tide-tables">
    </section>

    <p style="color:var(--muted);font-size:0.9rem;">Tide data: NOAA CO-OPS station 9450460 (Ketchikan), predictions (hi/lo, MLLW, local standard/daylight time). Refreshed with each nightly build; the marine-weather snapshot time below shows the latest fetch. For nearby ports, see <a href="ketchikan-tides.html">Ketchikan tides</a> and <a href="metlakatla-tides.html">Metlakatla tides</a>.</p>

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
      <p style="color:var(--muted);font-size:0.9rem;">There is no FAA camera in Saxman. The nearest is FAA WeatherCams Ketchikan at Ketchikan International Airport on Gravina Island, about 4.5 NM northwest across Tongass Narrows; all four views had posted images within minutes of our check on 2026-12-20 around 9:15 PM AKST. Point Higgins and Clover Pass, farther north, were also current. FAA&rsquo;s Minx Island and Twin Island sites had not posted a new image for about five hours, and Metlakatla&rsquo;s east camera had not updated since Dec 18, so we left them off. Ketchikan Public Utilities&rsquo; webcam page still says a new camera system is being installed. Expect dark frames on winter nights. Link only, not embedded or rehosted:</p>
      <ul class="news-list">
        <li><a href="https://weathercams.faa.gov/cameras/state/AK/cameraSite/117/summary" rel="noopener">FAA WeatherCams &mdash; Ketchikan International Airport (PAKT)</a> (four views across Tongass Narrows; link only)</li>
        <li><a href="https://weathercams.faa.gov/cameras/state/AK/cameraSite/235/summary" rel="noopener">FAA WeatherCams &mdash; Point Higgins</a> (four views at the north end of the Narrows; link only)</li>
        <li><a href="https://weathercams.faa.gov/cameras/state/AK/cameraSite/444/summary" rel="noopener">FAA WeatherCams &mdash; Clover Pass</a> (west and north views, north of Ketchikan; link only)</li>
        <li><a href="https://weathercams.faa.gov/cameras/state/AK/cameraSite/123/summary" rel="noopener">FAA WeatherCams &mdash; Metlakatla (MTM)</a> (seaplane base on the Metlakatla waterfront to the south; north, south and west views current; link only)</li>
      </ul>
      <p class="actions">
        <a class="btn btn-ghost" href="https://www.windy.com/55.3183/-131.5956" rel="noopener">View on Windy</a>
        <a class="btn btn-ghost" href="https://www.weather.gov/ajk/" rel="noopener">NWS Juneau</a>
        <a class="btn btn-ghost" href="https://www.ndbc.noaa.gov/" rel="noopener">NOAA NDBC</a>
        <a class="btn btn-ghost" href="https://marine.weather.gov/" rel="noopener">NWS Marine Weather</a>
      </p>
    </section>

    <section id="saxman-notes" aria-labelledby="sx-notes-heading">
      <h2 id="sx-notes-heading">Saxman boater notes (official links)</h2>
      <ul class="news-list">
        <li><a href="https://www.saxman.gov/1230/Seaport-Rentals-and-Moorage" rel="noopener">City of Saxman &mdash; Seaport Rentals and Moorage</a>: moorage and launch ramp; call City Hall for openings and rates; moorage application PDF.</li>
        <li><a href="https://www.saxman.gov/1270/Seaport-Committee" rel="noopener">City of Saxman &mdash; Seaport Committee</a>: advises the City Council on the harbor, seaport and moorage.</li>
        <li><a href="https://nauticalcharts.noaa.gov/publications/coast-pilot/files/cp8/CPB8_C04_WEB.pdf" rel="noopener">NOAA Coast Pilot 8, chapter 4 (PDF)</a>: Saxman, the seaport basin and barge terminal, Pennock Island, California Rock and Idaho Rock, and Ketchikan tides and currents.</li>
        <li><a href="https://www.ecfr.gov/current/title-33/chapter-I/subchapter-H/part-162/section-162.240" rel="noopener">33 CFR 162.240 &mdash; Tongass Narrows navigation regulations</a>.</li>
        <li><a href="https://seconference.org/program/south-tongass-highway-ferry-terminal-saxman-seaport/" rel="noopener">Southeast Conference &mdash; South Tongass Highway Ferry Terminal (Saxman Seaport)</a>: the planned AMHS terminal for the Saxman/Ketchikan&ndash;Metlakatla run.</li>
        <li><a href="https://saxmantribe.org/" rel="noopener">Organized Village of Saxman</a> (Saxman IRA Tribal Council) and <a href="https://www.saxman.gov/1243/Visitors" rel="noopener">City of Saxman visitors page</a>.</li>
        <li><a href="ketchikan-tides.html">Ketchikan tides</a> and <a href="metlakatla-tides.html">Metlakatla tides</a>.</li>
        <li><a href="https://www.adfg.alaska.gov/index.cfm?adfg=commercialbyareasoutheast.main" rel="noopener">ADF&amp;G Southeast Alaska commercial fisheries</a>.</li>
        <li><a href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA ENC chart viewer</a> (chart 17430 area; we link to NOAA&rsquo;s viewer and do not host charts).</li>
      </ul>
    </section>

{directory_html("saxman", "../")}

    <p style="color:var(--muted);font-size:0.92rem;">We checked these listings on 2026-12-20 against public sources: the City of Saxman <a href="https://www.saxman.gov/1230/Seaport-Rentals-and-Moorage" rel="noopener">Seaport Rentals and Moorage</a> page and staff directory, the Organized Village of Saxman site, the Three Bears Alaska store page, NOAA Coast Pilot 8, and the verified Ketchikan directory on this site (rows marked &ldquo;Ketchikan&rdquo; are about 2&ndash;3 miles north by road). We found no Saxman seafood processor, so the processors shown are Ketchikan plants. Listings are a courtesy, not an endorsement. Basic listings are free; a <a href="../advertise.html#local">Featured listing is $10/month or $100/year</a>. For corrections or a free listing, contact J.L. Miller at <a href="mailto:pacifictides.ak@gmail.com">pacifictides.ak@gmail.com</a> (email only).</p>

{local_news_html("saxman", "Saxman, AK")}

{signup_html("Saxman, AK", "../", "saxman")}

{affiliate_html()}
{ads_placeholder_html()}

    {others}

    <section class="sources">
      <h2>Sources</h2>
      <ul>
        <li>NOAA CO-OPS station <a href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9450460" rel="noopener">9450460 &mdash; Ketchikan</a> (harmonic station, established 1918; chart 17430; lat 55.3319, lng -131.6261; MDAPI verified 2026-12-20)</li>
        <li>NOAA CO-OPS current predictions: <a href="https://tidesandcurrents.noaa.gov/noaacurrents/predictions?id=PCT2781_1" rel="noopener">PCT2781 Saxman Spire, 0.2 mile south of</a> (subordinate to SEA0103 bin 8; flood 320&deg;, ebb 110&deg;); harmonic predictions only, not live observations</li>
        <li>Predictions API: <code>api.tidesandcurrents.noaa.gov/api/prod/datagetter</code> (product=predictions and currents_predictions)</li>
        <li>NWS coastal waters forecast zones PKZ036 Clarence Strait and PKZ641 Dixon Entrance to Cape Decision out to 15 NM (water points off Saxman return PKZ036 via api.weather.gov; the Saxman land point returns land zone AKZ330; forecast text from tgftp.nws.noaa.gov)</li>
        <li>NDBC observations: SXXA2 Saxman Landing (Marine Exchange of Alaska), KECA2 Ketchikan (NOAA 9450460), GIXA2 Guard Island (Marine Exchange of Alaska). All three reported within the hour at the 2026-12-20 check.</li>
        <li>NOAA Coast Pilot 8 chapter 4 (13 Dec 2026 edition); City of Saxman Seaport Rentals and Moorage, Seaport Committee, staff directory and visitors pages; City of Saxman Seaport Marina Moorage Application; Organized Village of Saxman; Southeast Conference Saxman Seaport project page; Three Bears Alaska store page (checked 2026-12-20)</li>
        <li>Webcams: FAA WeatherCams Ketchikan (site 117), Point Higgins (235), Clover Pass (444) and Metlakatla (123), link only</li>
        <li>Directory: <code>data/businesses.csv</code> rows for port_slug=saxman, each with its public source URL (verified 2026-12-20)</li>
      </ul>
    </section>
  </main>
{footer_html("../")}
</body>
</html>
"""
(ROOT/"pages/saxman-tides.html").write_text(page)
print("wrote pages/saxman-tides.html", len(page))
