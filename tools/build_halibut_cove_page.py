#!/usr/bin/env python3
"""One-off builder for pages/halibut-cove-tides.html (2026-12-22). Writes a skeleton with the
tide-tables / current-tables / marine-forecast blocks as placeholders; run
refresh_live_pages.py halibut-cove afterwards to fill them from NOAA/NWS/NDBC. Never invents data."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from directory_snippets import (
    affiliate_html, ads_placeholder_html, directory_html, local_news_html,
    signup_html, sponsor_html, footer_html, nav_html
)

ROOT = Path(__file__).resolve().parent.parent
URL = "https://pacifictides-ak.github.io/pages/halibut-cove-tides.html"
TITLE = "Halibut Cove AK Tides — Kachemak Bay, Halibut Cove Floats &amp; Glacier Spit (NOAA 9455556) | Pacific Tides"
DESC = ("Free Halibut Cove, Alaska tide tables from NOAA 9455556 (subordinate to Seldovia 9455500) and Glacier Spit current predictions (COI0422), "
        "plus Kachemak Bay marine forecasts, webcams, water taxi &amp; mailboat notes, and a verified harbor, oyster farm and shore directory.")

# other-alaska-ports list: copy from seldovia-tides.html, add Halibut Cove right after Seldovia
seldovia = (ROOT / "pages/seldovia-tides.html").read_text()
others = re.search(r'<section class="other-alaska-ports".*?</section>', seldovia, re.S).group(0)
others = others.replace('        <li><a href="halibut-cove-tides.html">Halibut Cove tides</a></li>\n', '')
others = others.replace(
    '        <li><a href="seldovia-tides.html">Seldovia tides</a></li>\n',
    '        <li><a href="seldovia-tides.html">Seldovia tides</a></li>\n        <li><a href="halibut-cove-tides.html">Halibut Cove tides</a></li>\n',
)
assert "halibut-cove-tides.html" in others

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
      "name": "Halibut Cove AK Tides — Kachemak Bay, Halibut Cove Floats & Glacier Spit (NOAA 9455556) | Pacific Tides",
      "description": "{DESC}",
      "isPartOf": {{ "@id": "https://pacifictides-ak.github.io/#website" }},
      "about": {{ "@id": "{URL}#dataset" }}
    }},
    {{
      "@type": "BreadcrumbList",
      "itemListElement": [
        {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "https://pacifictides-ak.github.io/" }},
        {{ "@type": "ListItem", "position": 2, "name": "Halibut Cove tides", "item": "{URL}" }}
      ]
    }},
    {{
      "@type": "Dataset",
      "@id": "{URL}#dataset",
      "name": "Halibut Cove AK tide predictions (NOAA 9455556)",
      "description": "High and low tide predictions for Halibut Cove, Kachemak Bay, Alaska (subordinate to Seldovia 9455500). Informational only; not for navigation.",
      "creator": {{ "@type": "Organization", "name": "NOAA Center for Operational Oceanographic Products and Services (CO-OPS)" }},
      "license": "https://www.commerce.gov/page/license-noaa-data",
      "identifier": "9455556",
      "url": "{URL}",
      "isBasedOn": "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?station=9455556&product=predictions",
      "temporalCoverage": "2026",
      "spatialCoverage": {{
        "@type": "Place",
        "name": "Halibut Cove, Kachemak Bay, Alaska",
        "geo": {{ "@type": "GeoCoordinates", "latitude": 59.5967, "longitude": -151.22 }}
      }},
      "isAccessibleForFree": true
    }}
  ]
}}
  </script>
  <link rel="stylesheet" href="../style.css">
</head>
<body class="port port-halibut-cove">
{nav_html("../")}
  <main class="wrap">
    <p class="crumb"><a href="../index.html">Directory</a> / Southcentral Alaska / Halibut Cove, AK</p>
    <h1>Halibut Cove tides &mdash; Kachemak Bay, state floats &amp; Glacier Spit</h1>
    <p class="lede">
      High and low tides for the coming week from NOAA station
      <strong>9455556</strong> (Halibut Cove, Kachemak Bay &mdash; 59.5967, -151.22), subordinate to Seldovia (<strong>9455500</strong>: high tide &minus;3 min / +0.7 ft, low tide &minus;5 min / +0.0 ft).
      Times are local (AKST/AKDT). Heights are feet above Mean Lower Low Water (MLLW).
      Halibut Cove is a car-free boardwalk community on the south shore of Kachemak Bay about 6 miles across from Homer Spit, bordering 400,000-acre Kachemak Bay State Park and reached only by boat or floatplane.
    </p>

    <section class="halibut-cove-callout" aria-labelledby="hc-callout-heading">
      <h2 id="hc-callout-heading">Tide, float, mailboat &amp; provisioning notes</h2>
      <p><strong>Big Christmas-week tides.</strong> In NOAA predictions fetched 2026-12-22, the largest swing comes on <strong>Friday, December 25, 2026</strong>:
      a <strong>22.9 ft</strong> high at <strong>2:54 PM</strong> falling to a <strong>&minus;4.8 ft</strong> low at <strong>9:27 PM</strong>, a drop of about <strong>27.8 ft</strong> in roughly six and a half hours.
      The evening before (December 24) also hits <strong>&minus;4.8 ft</strong> at <strong>8:41 PM</strong>. Plan gangway slopes, dinghy tie-ups, and shallow-water approaches into Halibut Cove Lagoon carefully around minus tides.</p>
      <p><strong>Currents off Glacier Spit.</strong> NOAA&rsquo;s nearest current-prediction station, <strong>COI0422</strong> (listed by NOAA as &ldquo;Glacier Split&rdquo;, 59.6667, -151.1916; Cook Inlet 2004 survey, bin 21 at 14 ft depth),
      shows gentle open-bay currents around <strong>0.5&ndash;0.6 kt</strong> peak flood (041&deg;) and ebb (234&deg;) during Christmas week. Expect stronger localized flows inside narrow cove entrances and the Halibut Cove Lagoon sill during spring tides.</p>
      <p><strong>No fuel dock, no road, no shore seafood plant.</strong> Halibut Cove has <strong>no public fuel dock, no grocery store, and no boatyard or haul-out</strong>.
      Boaters and vessel operators run about 6 NM across Kachemak Bay to <strong>Homer Spit</strong> for fuel (Petro Marine Services, Homerun Oil), haul-outs (Northern Enterprises, Homer Boat Yard), chandleries, groceries, pharmacy, hospital, and seafood processors.
      Locally, <strong>Alaska Shellfish Farms</strong> raises cold-water oysters and blue mussels in the cove.</p>
      <p><strong>State floats &amp; mailboat access.</strong> The Alaska DOT&amp;PF Harbor Directory lists the <strong>Halibut Cove Floats</strong> with a 6&prime;&times;50&prime; gangway and depths of &minus;5, &minus;14, and &minus;22 ft; Kachemak Bay State Park maintains a separate public dock and ramp at the south end of Halibut Cove Lagoon near the Ranger Station and East Cabin.
      The mailboat <strong>Stormbird</strong> runs Tuesdays and Fridays (departing Halibut Cove 10:00 AM, returning from Homer 2:00 PM per local lodging schedules; confirm before travel). In summer, the <strong>Danny J</strong> ferry serves The Saltry on West Ismailof Island (private &mdash; water taxis require a reservation or stay to land there). Always verify access and private-dock rules before landing.</p>
      <p><strong>Kachemak Bay weather.</strong> Halibut Cove sits in NWS marine zone <strong>PKZ741 (Kachemak Bay)</strong>, where outer-bay winds and seas often run higher than inner-bay readings. Outside the bay, check <strong>PKZ742 (Cook Inlet, Kalgin Island to Point Bede)</strong>.</p>
      <p style="color:var(--muted);font-size:0.9rem;">Computed from NOAA CO-OPS station 9455556 hi/lo and COI0422 bin 21 current predictions (fetched 2026-12-22 AKST), Alaska DOT&amp;PF Harbor Directory (2018), Alaska State Parks, and operator pages. Not for navigation. The nightly refresh updates the tables below, not this paragraph&rsquo;s dated figures.</p>
    </section>

    <p class="actions">
      <a class="btn" href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9455556" rel="noopener">Official NOAA predictions</a>
      <a class="btn btn-ghost" href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9455556" rel="noopener">Station home</a>
      <a class="btn btn-ghost" href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA chart viewer</a>
      <a class="btn btn-ghost" href="https://www.windy.com/59.5967/-151.2200" rel="noopener">View on Windy</a>
    </p>

    <aside class="notice">
      <strong>Not for navigation. Not official.</strong> We copy the tide times and heights below from NOAA CO-OPS predictions for convenience. Always check
      <a href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9455556" rel="noopener">NOAA Tides &amp; Currents</a>
      and current NOAA charts before you work or play on the water. Pacific Tides is not affiliated with or endorsed by NOAA or the National Weather Service.
    </aside>

{sponsor_html("Halibut Cove, AK", "../")}

    <section class="tide-tables">
    </section>

    <p style="color:var(--muted);font-size:0.9rem;">Tide data: NOAA CO-OPS station 9455556 (Halibut Cove, Kachemak Bay; subordinate to Seldovia 9455500), predictions (hi/lo, MLLW, local standard/daylight time). Refreshed with each nightly build; the marine-weather snapshot time below shows the latest fetch.</p>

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
      <p style="color:var(--muted);font-size:0.9rem;">Halibut Cove has no dedicated public harbor webcam. These free, publicly viewable cameras cover Kachemak Bay across from and adjacent to the cove (link only &mdash; images belong to their owners and are not embedded or rehosted):</p>
      <ul class="news-list">
        <li><a href="https://www.homerwebcams.com/" rel="noopener">Homer Webcams</a> (Homer Harbor and Homer Spit, ~6 miles across Kachemak Bay; updated frequently; link only)</li>
        <li><a href="https://blueview.mxak.org/?feature=680bd08f3c97c4726cc17623&amp;source=Weather+Cameras" rel="noopener">Marine Exchange of Alaska &mdash; Homer Spit webcam</a> (free public weather camera overlooking Kachemak Bay; link only)</li>
        <li><a href="https://weathercams.faa.gov/map/-151.12881,59.447587,9/cameraSite/100/summary/camera" rel="noopener">FAA WeatherCams &mdash; Homer (HOM / PAHO)</a> (free public aviation weather cameras; link only)</li>
        <li><a href="https://www.webcoos.org/cameras/kasitsna_dock/" rel="noopener">WebCOOS &mdash; Kasitsna Bay Laboratory Dock camera</a> (south shore of Kachemak Bay, west of Halibut Cove; link only)</li>
        <li><a href="https://www.webcoos.org/cameras/seldovia_dock/" rel="noopener">WebCOOS &mdash; Seldovia City Dock camera</a> (south shore of Kachemak Bay at Seldovia; link only)</li>
      </ul>
      <p class="actions">
        <a class="btn btn-ghost" href="https://www.windy.com/59.5967/-151.2200" rel="noopener">View on Windy</a>
        <a class="btn btn-ghost" href="https://www.weather.gov/afc/" rel="noopener">NWS Anchorage</a>
        <a class="btn btn-ghost" href="https://www.ndbc.noaa.gov/" rel="noopener">NOAA NDBC</a>
        <a class="btn btn-ghost" href="https://marine.weather.gov/" rel="noopener">NWS Marine Weather</a>
      </p>
    </section>

    <section id="halibut-cove-notes" aria-labelledby="hc-notes-heading">
      <h2 id="hc-notes-heading">Halibut Cove boater notes (official links)</h2>
      <ul class="news-list">
        <li><a href="https://dnr.alaska.gov/parks/aspunits/kenai/kachemakbaysp.htm" rel="noopener">Kachemak Bay State Park (Alaska DNR)</a>: park access, trailheads, mooring/cabin notes, and backcountry updates.</li>
        <li><a href="https://dnr.alaska.gov/parks/aspcabins/halibutcoveeastcabin.htm" rel="noopener">Halibut Cove Lagoon East Cabin (Alaska State Parks)</a>: reservation details near the lagoon public dock and ramp.</li>
        <li><a href="https://dot.alaska.gov/stwdmno/ports/assets/pdf/directory/directory.pdf" rel="noopener">Alaska Harbor Directory (State DOT&amp;PF, PDF)</a>: Halibut Cove Floats layout and depth sketch (2018; confirm current conditions before docking).</li>
        <li><a href="https://www.cityofhomer-ak.gov/port" rel="noopener">City of Homer Port &amp; Harbor</a>: nearest full-service harbor across Kachemak Bay (~6 NM; 907-235-3160, VHF 16).</li>
        <li><a href="https://www.nationalfisherman.com/pilothouse-guide/homer" rel="noopener">National Fisherman Pilothouse Guide &mdash; Homer</a>: Homer harbor, fuel, haul-out, and marine-service overview.</li>
        <li><a href="https://www.adfg.alaska.gov/index.cfm?adfg=fishingSportByArea.main" rel="noopener">ADF&amp;G sport fishing by area</a> and <a href="https://www.adfg.alaska.gov/index.cfm?adfg=commercialbyarealci.main" rel="noopener">commercial fisheries, Lower Cook Inlet</a>.</li>
        <li><a href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA ENC chart viewer</a> (we link to NOAA&rsquo;s viewer and do not host charts).</li>
      </ul>
    </section>

{directory_html("halibut-cove", "../")}

{local_news_html("halibut-cove", "Halibut Cove, AK")}

{signup_html("Halibut Cove, AK", "../", "halibut-cove")}

{affiliate_html()}
{ads_placeholder_html()}

    {others}

    <section class="sources">
      <h2>Sources</h2>
      <ul>
        <li>NOAA CO-OPS station <a href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9455556" rel="noopener">9455556 &mdash; Halibut Cove, Kachemak Bay</a> (subordinate to Seldovia 9455500: HW &minus;3 min / +0.7 ft, LW &minus;5 min / +0.0 ft; lat 59.5967, lng -151.22; MDAPI metadata verified 2026-12-22)</li>
        <li>NOAA CO-OPS current predictions: <a href="https://tidesandcurrents.noaa.gov/noaacurrents/predictions?id=COI0422_21" rel="noopener">COI0422 Glacier Spit (NOAA label &ldquo;Glacier Split&rdquo;, bin 21)</a>, Cook Inlet 2004 current survey; harmonic predictions only, not live observations</li>
        <li>Predictions API: <code>api.tidesandcurrents.noaa.gov/api/prod/datagetter</code> (product=predictions and currents_predictions)</li>
        <li>NWS coastal waters forecast zones PKZ741 Kachemak Bay and PKZ742 Cook Inlet Kalgin Island to Point Bede (text from tgftp.nws.noaa.gov)</li>
        <li>NDBC observations: HMSA2 Homer Spit (MXAK), OVIA2 Seldovia (NOAA 9455500), 46108 Lower Cook Inlet buoy (AOOS), FILA2 Flat Island Light</li>
        <li>Alaska DOT&amp;PF Harbor Directory (2018); Alaska State Parks (DNR); City of Homer Port &amp; Harbor; National Fisherman; Halibut Cove operators and local directory pages (all checked 2026-12-22)</li>
        <li>Webcams: Homer Webcams, Marine Exchange of Alaska, FAA WeatherCams, and WebCOOS (AOOS) — all free public links, not embedded or rehosted</li>
        <li>Directory: <code>data/businesses.csv</code> rows for port_slug=halibut-cove (local Halibut Cove businesses plus nearest-port Homer services labeled clearly), each with its public source URL (verified 2026-12-22)</li>
      </ul>
    </section>
  </main>
{footer_html("../")}
</body>
</html>
"""
(ROOT / "pages/halibut-cove-tides.html").write_text(page)
print("wrote pages/halibut-cove-tides.html:", len(page), "bytes")
