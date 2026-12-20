#!/usr/bin/env python3
"""One-off builder for pages/chenega-bay-tides.html (2026-12-19). Writes a skeleton with the
tide-tables / current-tables / marine-forecast blocks as placeholders; run
refresh_live_pages.py chenega-bay afterwards to fill them from NOAA/NWS/NDBC. Never invents data."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from directory_snippets import (affiliate_html, ads_placeholder_html, directory_html, local_news_html, signup_html, sponsor_html, footer_html, nav_html)

ROOT = Path(__file__).resolve().parent.parent
URL = "https://pacifictides-ak.github.io/pages/chenega-bay-tides.html"
TITLE = "Chenega Bay AK Tides — Sawmill Bay, Evans Island &amp; Prince William Sound (NOAA 9454764) | Pacific Tides"
DESC = ("Free Chenega Bay, Alaska tide tables from NOAA 9454764 (Sawmill Bay, Evans Island) and Sawmill Bay entrance current predictions (PWS0715), plus the NWS Southwest Prince William Sound forecast, "
        "FAA WeatherCams Chenega Bay, AMHS ferry and Alaska Air Transit notes, and a verified marine and shore directory.")

ap = (ROOT/"pages/anchor-point-tides.html").read_text()
others = re.search(r'<section class="other-alaska-ports".*?</section>', ap, re.S).group(0)
others = others.replace('        <li><a href="chenega-bay-tides.html">Chenega Bay tides</a></li>\n', '')
assert '        <li><a href="anchor-point-tides.html">Anchor Point tides</a></li>\n' in others
others = others.replace('        <li><a href="anchor-point-tides.html">Anchor Point tides</a></li>\n', '        <li><a href="anchor-point-tides.html">Anchor Point tides</a></li>\n        <li><a href="chenega-bay-tides.html">Chenega Bay tides</a></li>\n')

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
      "name": "Chenega Bay AK Tides — Sawmill Bay, Evans Island & Prince William Sound (NOAA 9454764) | Pacific Tides",
      "description": "{DESC}",
      "isPartOf": {{ "@id": "https://pacifictides-ak.github.io/#website" }},
      "about": {{ "@id": "{URL}#dataset" }}
    }},
    {{
      "@type": "BreadcrumbList",
      "itemListElement": [
        {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "https://pacifictides-ak.github.io/" }},
        {{ "@type": "ListItem", "position": 2, "name": "Prince William Sound overview", "item": "https://pacifictides-ak.github.io/pages/prince-william-sound-tides.html" }},
        {{ "@type": "ListItem", "position": 3, "name": "Chenega Bay tides", "item": "{URL}" }}
      ]
    }},
    {{
      "@type": "Dataset",
      "@id": "{URL}#dataset",
      "name": "Chenega Bay AK tide predictions (NOAA 9454764, Sawmill Bay, Evans Island)",
      "description": "High and low tide predictions for Chenega Bay, Alaska (Sawmill Bay, Evans Island, Prince William Sound). Informational only; not for navigation.",
      "creator": {{ "@type": "Organization", "name": "NOAA Center for Operational Oceanographic Products and Services (CO-OPS)" }},
      "license": "https://www.commerce.gov/page/license-noaa-data",
      "identifier": "9454764",
      "url": "{URL}",
      "isBasedOn": "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter",
      "spatialCoverage": {{ "@type": "Place", "name": "Sawmill Bay, Evans Island, near Chenega Bay, Prince William Sound, Alaska",
        "geo": {{ "@type": "GeoCoordinates", "latitude": 60.0517, "longitude": -148.065 }} }}
    }}
  ]
}}
  <\/script>
  <link rel="stylesheet" href="../style.css">
</head>
<body class="port port-chenega-bay">
{nav_html("../")}
  <main class="wrap">
    <p class="crumb"><a href="../index.html">Directory</a> / Southcentral Alaska / <a href="prince-william-sound-tides.html">Prince William Sound</a> / Chenega Bay, AK</p>
    <h1>Chenega Bay tides — Sawmill Bay, Crab Bay harbor &amp; southwest Prince William Sound</h1>
    <p class="lede">
      High and low tides for the coming week from NOAA station
      <strong>9454764</strong> (Sawmill Bay, Evans Island &mdash; 60.0517, -148.065; subordinate station referred to Cordova 9454050: high water &minus;3 min and &minus;1.2 ft, low water +3 min, per NOAA MDAPI),
      plus tidal currents at the Sawmill Bay entrance from NOAA <strong>PWS0715</strong> (Sawmill Bay Entr., Evans Island; default bin 12 at 14 ft).
      Times are local (AKST/AKDT). Heights are feet above Mean Lower Low Water (MLLW).
      Chenega Bay (the village was renamed Chenega in 2018, per Chugachmiut) is a Chugach Alutiiq village on the west side of Crab Bay, on the east side of Evans Island in southwest Prince William Sound.
      The Alaska Marine Highway lists it 67 nautical miles southeast of Whittier. It is reached only by boat or plane: the state ferry, scheduled Alaska Air Transit flights from Anchorage, charters and water taxis.
      The present village was settled in 1984 after the original Chenega village on Chenega Island, 13 miles north, was destroyed by the 1964 earthquake tsunami.
    </p>

    <section class="chenega-bay-callout" aria-labelledby="cb-callout-heading">
      <h2 id="cb-callout-heading">Small harbor, weak currents in the bay &amp; the Christmas Eve tide swing</h2>
      <p><strong>Harbor &amp; fuel.</strong> NOAA Coast Pilot 9 (chapter 4, 13 Dec 2026 edition) describes a small boat harbor with a floating pier for seaplanes and small craft on the west side of Crab Bay, marked by a daybeacon,
      with 15 slips and diesel fuel, gasoline and water. The Alaska DOT&amp;PF Alaska Harbor Directory lists the Chenega Bay Boat Harbor as operated by the State of Alaska DOT&amp;PF, with no harbormaster, open moorage, capacity 21,
      a seaplane float, fuel available, and no grid, repair facilities or waste disposal (vessels must keep all waste aboard). No current fuel seller, hours or prices are published, so confirm fuel with the Chenega IRA Council before you count on it.
      A reef covered 1 fathom lies about 300 yards southeast of the daybeacon, and two steel pilings are reported across from the harbor. The Coast Pilot notes little or no current in Sawmill Bay, and a local magnetic disturbance reported there in 1974.</p>
      <p><strong>Christmas Eve tide swing.</strong> In NOAA predictions fetched 2026-12-19, the largest drop in the coming week falls on <strong>Thursday, December 24, 2026</strong>:
      a <strong>14.6 ft</strong> high at <strong>12:51 PM</strong> followed by a <strong>&minus;3.2 ft</strong> low at <strong>7:44 PM</strong>, a <strong>17.8 ft swing</strong> in about seven hours.
      At NOAA current station <strong>PWS0715</strong> (Sawmill Bay entrance, 14 ft depth) the currents are gentle: flood sets 57&deg; and ebb 234&deg;, with a peak ebb of about <strong>1.0 kt</strong> (0.96 kt on December 26 at 6:11 AM) and a peak flood of <strong>0.6 kt</strong>.
      Nearby Prince of Wales Passage (PWS0714, west of Evans Island) is stronger, with a 2.2 kt ebb on December 24 at 3:33 PM.</p>
      <p><strong>Getting there &amp; services.</strong> The Alaska Marine Highway lists a Chenega Bay ferry terminal (CHB) in town (reservations 800-642-0066). Alaska Air Transit flies scheduled Anchorage&ndash;Chenega round trips on Sundays and Thursdays (schedule effective November 8, 2026).
      Whittier-based water taxis run into western Prince William Sound. The village has a clinic (Arch Priest Nicholas Kompkoff Clinic) and a post office, but AMHS says it has no visitor services, and the DOT&amp;PF harbor directory lists no grocery or lodging.
      Port Ashton Lodge on Sawmill Bay says it is retiring and no longer accepts reservations. The nearest full-service harbor, fuel dock, processors and store are in Whittier.</p>
      <p style="color:var(--muted);font-size:0.9rem;">Computed from NOAA CO-OPS hi/lo and current predictions (fetched 2026-12-19 AKST), NOAA Coast Pilot 9 chapter 4, the Alaska DOT&amp;PF Alaska Harbor Directory, AMHS, Alaska Air Transit and Chugachmiut. Not for navigation. The nightly refresh updates the tables below but not this paragraph&rsquo;s dated figures.</p>
    </section>

    <p class="actions">
      <a class="btn" href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9454764" rel="noopener">Official NOAA predictions</a>
      <a class="btn btn-ghost" href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9454764" rel="noopener">Station home</a>
      <a class="btn btn-ghost" href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA chart viewer</a>
      <a class="btn btn-ghost" href="https://www.windy.com/60.065/-148.011" rel="noopener">View on Windy</a>
    </p>

    <aside class="notice">
      <strong>Not for navigation. Not official.</strong> We copy the tide times and heights below from NOAA CO-OPS predictions for convenience. Always check
      <a href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9454764" rel="noopener">NOAA Tides &amp; Currents</a>
      and current NOAA charts before you work or play on the water. Pacific Tides is not affiliated with or endorsed by NOAA or the National Weather Service.
    </aside>

{sponsor_html("Chenega Bay, AK", "../")}

    <section class="tide-tables">
    </section>

    <p style="color:var(--muted);font-size:0.9rem;">Tide data: NOAA CO-OPS station 9454764 (Sawmill Bay, Evans Island), predictions (hi/lo, MLLW, local standard/daylight time). Refreshed with each nightly build; the marine-weather snapshot time below shows the latest fetch.</p>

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
      <p style="color:var(--muted);font-size:0.9rem;">The FAA runs a free public WeatherCams site at Chenega Bay Airport (C05), about a mile from the harbor, with north, east, south and west views; all four posted images within minutes of our check on 2026-12-19 around 9:15 PM AKST (night images are dark). The nearest other PWS FAA cameras are at Whittier. Link only, not embedded or rehosted:</p>
      <ul class="news-list">
        <li><a href="https://weathercams.faa.gov/cameras/state/AK/cameraSite/1126/summary" rel="noopener">FAA WeatherCams &mdash; Chenega Bay (C05)</a> (four views from the village airport; link only)</li>
        <li><a href="https://weathercams.faa.gov/cameras/state/AK/cameraSite/2/summary" rel="noopener">FAA WeatherCams &mdash; Whittier (PAWR)</a> (nearest other PWS FAA site, Passage Canal; link only)</li>
      </ul>
      <p class="actions">
        <a class="btn btn-ghost" href="https://www.windy.com/60.065/-148.011" rel="noopener">View on Windy</a>
        <a class="btn btn-ghost" href="https://www.weather.gov/afc/" rel="noopener">NWS Anchorage</a>
        <a class="btn btn-ghost" href="https://www.ndbc.noaa.gov/" rel="noopener">NOAA NDBC</a>
        <a class="btn btn-ghost" href="https://marine.weather.gov/" rel="noopener">NWS Marine Weather</a>
      </p>
    </section>

    <section id="chenega-bay-notes" aria-labelledby="cb-notes-heading">
      <h2 id="cb-notes-heading">Chenega Bay boater notes (official links)</h2>
      <ul class="news-list">
        <li><a href="https://nauticalcharts.noaa.gov/publications/coast-pilot/files/cp9/CPB9_C04_WEB.pdf" rel="noopener">NOAA Coast Pilot 9, chapter 4 (PDF)</a>: Sawmill Bay, Crab Bay and Chenega Bay &mdash; entrances, the oil-spill deflection boom buoys at the Sawmill Bay entrance, harbor, ferry pier, and the Port San Juan hatchery wharf.</li>
        <li><a href="https://dot.alaska.gov/amhs/comm/chb_tat.shtml" rel="noopener">Alaska Marine Highway &mdash; Chenega Bay &amp; Tatitlek</a>: terminal in town; reservations 800-642-0066. <a href="https://dot.alaska.gov/amhs/schedules.shtml" rel="noopener">Current AMHS schedules</a>.</li>
        <li><a href="https://www.flyaat.com/chenega" rel="noopener">Alaska Air Transit &mdash; Chenega schedule</a> (Anchorage Merrill Field, Sundays and Thursdays).</li>
        <li><a href="https://www.chugachmiut.org/about-us/about-chugachmiut/service-area/chenega/" rel="noopener">Chugachmiut &mdash; Chenega</a>: village history, the Chenega IRA Council, and access by air or water only.</li>
        <li><a href="prince-william-sound-tides.html">Prince William Sound ports overview</a>, <a href="whittier-tides.html">Whittier tides</a>, <a href="valdez-tides.html">Valdez tides</a> and <a href="cordova-tides.html">Cordova tides</a>.</li>
        <li><a href="https://www.adfg.alaska.gov/index.cfm?adfg=commercialbyareapws.main" rel="noopener">ADF&amp;G Prince William Sound &amp; Copper River commercial fisheries</a>.</li>
        <li><a href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA ENC chart viewer</a> (chart 16701 area; we link to NOAA&rsquo;s viewer and do not host charts).</li>
      </ul>
    </section>

{directory_html("chenega-bay", "../")}

{local_news_html("chenega-bay", "Chenega Bay, AK")}

{signup_html("Chenega Bay, AK", "../", "chenega-bay")}

{affiliate_html()}
{ads_placeholder_html()}

    {others}

    <section class="sources">
      <h2>Sources</h2>
      <ul>
        <li>NOAA CO-OPS station <a href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9454764" rel="noopener">9454764 &mdash; Sawmill Bay, Evans Island</a> (subordinate to Cordova 9454050; gauge July&ndash;August 1978; lat 60.0517, lng -148.065; MDAPI verified 2026-12-19)</li>
        <li>NOAA CO-OPS current predictions: <a href="https://tidesandcurrents.noaa.gov/noaacurrents/predictions?id=PWS0715_12" rel="noopener">PWS0715 Sawmill Bay Entr., Evans Island (bin 12, depth 14 ft, the NOAA API default)</a>; harmonic predictions only, not live observations</li>
        <li>Predictions API: <code>api.tidesandcurrents.noaa.gov/api/prod/datagetter</code> (product=predictions and currents_predictions)</li>
        <li>NWS coastal waters forecast zone PKZ726 Southwest Prince William Sound (Sawmill Bay and the Sawmill Bay entrance points return PKZ726 via api.weather.gov; the village point on land returns land zone AKZ728; forecast text from tgftp.nws.noaa.gov)</li>
        <li>NDBC observations: PPXA2 Point Pigot (Marine Exchange of Alaska), WIXA2 Whittier AMHS terminal, 46081 Western Prince William Sound buoy. All three reported within the hour at the 2026-12-19 check.</li>
        <li>NOAA Coast Pilot 9 chapter 4; Alaska DOT&amp;PF Alaska Harbor Directory (Chenega Bay Boat Harbor); AMHS Chenega Bay community page; Chugachmiut clinic and service-area pages; Alaska Air Transit Chenega schedule; individual business websites (checked 2026-12-19)</li>
        <li>Webcams: FAA WeatherCams Chenega Bay (C05, site 1126) and Whittier (site 2), link only</li>
        <li>Directory: <code>data/businesses.csv</code> rows for port_slug=chenega-bay, each with its public source URL (verified 2026-12-19)</li>
      </ul>
    </section>
  </main>
{footer_html("../")}
</body>
</html>
"""
(ROOT/"pages/chenega-bay-tides.html").write_text(page)
print("wrote pages/chenega-bay-tides.html", len(page))
