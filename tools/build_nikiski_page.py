#!/usr/bin/env python3
"""One-off builder for pages/nikiski-tides.html (2026-12-23). Writes a skeleton with the
tide-tables / current-tables / marine-forecast blocks as placeholders; run
refresh_live_pages.py nikiski afterwards to fill them from NOAA/NWS/NDBC. Never invents data."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from directory_snippets import (
    affiliate_html, ads_placeholder_html, directory_html, local_news_html,
    signup_html, sponsor_html, footer_html, nav_html
)

ROOT = Path(__file__).resolve().parent.parent
URL = "https://pacifictides-ak.github.io/pages/nikiski-tides.html"
TITLE = "Nikiski AK Tides — Upper Cook Inlet, East Foreland &amp; Tesoro Pier Currents (NOAA 9455760) | Pacific Tides"
DESC = ("Free Nikiski, Alaska tide tables from NOAA 9455760 (NWLON primary station) and Tesoro Pier current predictions (COI0801), "
        "plus Upper Cook Inlet marine forecasts, Coast Pilot 9 ice/shoal/VHF notes, FAA webcams, and a verified marine &amp; shore directory.")

# other-alaska-ports list: copy from kenai-tides.html, add Nikiski right after Kenai
kenai = (ROOT / "pages/halibut-cove-tides.html").read_text()
others = re.search(r'<section class="other-alaska-ports".*?</section>', kenai, re.S).group(0)
if "nikiski-tides.html" not in others:
    others = others.replace(
        '<li><a href="homer-tides.html">Homer tides</a></li>',
        '<li><a href="nikiski-tides.html">Nikiski tides</a></li>\n        <li><a href="homer-tides.html">Homer tides</a></li>'
    )
assert "nikiski-tides.html" in others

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
      "name": "Nikiski AK Tides — Upper Cook Inlet, East Foreland & Tesoro Pier Currents (NOAA 9455760) | Pacific Tides",
      "description": "{DESC}",
      "isPartOf": {{ "@id": "https://pacifictides-ak.github.io/#website" }},
      "about": {{ "@id": "{URL}#dataset" }}
    }},
    {{
      "@type": "BreadcrumbList",
      "itemListElement": [
        {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "https://pacifictides-ak.github.io/" }},
        {{ "@type": "ListItem", "position": 2, "name": "Nikiski tides", "item": "{URL}" }}
      ]
    }},
    {{
      "@type": "Dataset",
      "@id": "{URL}#dataset",
      "name": "Nikiski AK tide predictions (NOAA 9455760)",
      "description": "High and low tide predictions for Nikiski, Upper Cook Inlet, Alaska (NWLON primary harmonic reference station 9455760, SHEF NKTA2). Informational only; not for navigation.",
      "creator": {{ "@type": "Organization", "name": "NOAA Center for Operational Oceanographic Products and Services (CO-OPS)" }},
      "license": "https://www.commerce.gov/page/license-noaa-data",
      "identifier": "9455760",
      "url": "{URL}",
      "isBasedOn": "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?station=9455760&product=predictions",
      "temporalCoverage": "2026",
      "spatialCoverage": {{
        "@type": "Place",
        "name": "Nikiski, Upper Cook Inlet, Alaska",
        "geo": {{ "@type": "GeoCoordinates", "latitude": 60.6833, "longitude": -151.398 }}
      }},
      "isAccessibleForFree": true
    }}
  ]
}}
  </script>
  <link rel="stylesheet" href="../style.css">
</head>
<body class="port port-nikiski">
{nav_html("../")}
  <main class="wrap">
    <p class="crumb"><a href="../index.html">Directory</a> / Southcentral Alaska / Nikiski, AK</p>
    <h1>Nikiski tides &mdash; Upper Cook Inlet, East Foreland &amp; Tesoro Pier</h1>
    <p class="lede">
      High and low tides for the coming week from NOAA station
      <strong>9455760</strong> (Nikiski, Upper Cook Inlet &mdash; 60.6833, -151.398; NWLON primary harmonic reference station, SHEF <strong>NKTA2</strong>; great diurnal range <strong>20.54 ft</strong>, mean range <strong>17.68 ft</strong>, 2012&ndash;2016 tidal epoch).
      Times are local (AKST/AKDT). Heights are feet above Mean Lower Low Water (MLLW).
      Nikiski sits on the west coast of the Kenai Peninsula about 13 miles north of Kenai near East Foreland, serving as Cook Inlet&rsquo;s primary industrial deep-draft energy, fertilizer, and offshore-support port.
    </p>

    <section class="nikiski-callout" aria-labelledby="nikiski-callout-heading">
      <h2 id="nikiski-callout-heading">Tide, current, ice &amp; wharf notes (Coast Pilot 9)</h2>
      <p><strong>Big Christmas-week tides &amp; 5-knot flood.</strong> In NOAA predictions fetched 2026-12-23, Nikiski swings <strong>28.8 ft</strong> across the week from a <strong>23.9 ft</strong> high down to a <strong>&minus;4.9 ft</strong> low.
      At <strong>Tesoro Pier, N of (COI0801, bin 7, 15 ft depth)</strong>, peak predicted current reaches <strong>5.16 kt flood</strong> (353&deg; N) early <strong>Friday, December 25, 2026 at 3:25 AM</strong> and <strong>3.72 kt ebb</strong> (149&deg; SSE) on December 23 at 7:13 PM.
      Per NOAA U.S. Coast Pilot 9, Chapter 4 (20 Dec 2026), strong southwest winds during a flood tide drive heavy swells onto the Nikiski piers and can extend flood currents on neap tides <strong>1 to 2 hours later than predicted</strong>.</p>
      <p><strong>No public small boat harbor.</strong> Nikiski has <strong>three private deep-draft T-head piers</strong> (Nutrien ammonia/urea wharf, 45 ft alongside; Kenai LNG terminal dock, 40 ft alongside; Kenai Pipe Line / Marathon petroleum wharf, 42 ft alongside), <strong>one shallow-draft rig-tenders wharf</strong> (APC Natchiq, 600-ft face &mdash; <em>dries at low water</em>), and the private <strong>OSK / Arness Terminal</strong> barge dock in Nikiski Bay. There is no public small-craft moorage basin or municipal harbormaster in Nikiski &mdash; recreational and commercial small craft use Kenai City Dock (~13 mi south), Homer Harbor, or Anchorage.</p>
      <p><strong>Winter ice, shoals &amp; VHF traffic.</strong> Ice floes are a severe hazard at Nikiski in January and February, strongest on the flood about two hours before high-water slack, and <strong>all Cook Inlet buoys north of Anchor Point are removed from station during winter months (Nov&ndash;Apr)</strong>.
      A <strong>7-mile shoal</strong> with charted depths of 2&frac12; to 6 fathoms lies about 1.8 miles off the Nikiski piers (deeper water lies inside, between the shoal and the piers).
      <strong>East Foreland Light</strong> (60&deg;43&prime;10&Prime;N, 151&deg;24&prime;27&Prime;W) is a major Cook Inlet transit turn point and <em>Securit&eacute;</em> broadcast reporting point: monitor <strong>VHF-FM Ch 16</strong> (Securit&eacute;), <strong>Ch 13</strong> (bridge-to-bridge), and <strong>Ch 10</strong> (tugs). Commercial salmon setnets line the beaches from Kenai past East Foreland in June and July.</p>
      <p><strong>NOAA PORTS&reg; live feed &amp; Nikiski Bay anchorage.</strong> Station 9455760 is a NOAA PORTS&reg; site reporting water level, wind, and barometric pressure every 10 minutes (also mirrored on NDBC <code>NKTA2</code> below). Nikiski Bay (between Arness Terminal and Boulder Point) offers anchorage in 3&ndash;5 fathoms sheltered from east and south winds but open to north blows; keep clear of charted submerged pipelines northwest of the anchorage and currents reaching 3&ndash;6 knots.</p>
    </section>

    <p class="actions">
      <a class="btn" href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9455760" rel="noopener">Official NOAA predictions</a>
      <a class="btn btn-ghost" href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9455760" rel="noopener">Station home</a>
      <a class="btn btn-ghost" href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA chart viewer</a>
      <a class="btn btn-ghost" href="https://www.windy.com/60.6833/-151.3980" rel="noopener">View on Windy</a>
    </p>

    <aside class="notice">
      <strong>Not for navigation. Not official.</strong> We copy the tide times and heights below from NOAA CO-OPS predictions for convenience. Always check
      <a href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9455760" rel="noopener">NOAA Tides &amp; Currents</a>
      and current NOAA charts before you work or play on the water. Pacific Tides is not affiliated with or endorsed by NOAA or the National Weather Service.
    </aside>

{sponsor_html("Nikiski, AK", "../")}

    <section class="tide-tables">
    </section>

    <p style="color:var(--muted);font-size:0.9rem;">Tide data: NOAA CO-OPS station 9455760 (Nikiski, Upper Cook Inlet; NWLON primary harmonic reference station, SHEF NKTA2; epoch 2012&ndash;2016: MHHW 27.14 ft, MHW 26.41 ft, MSL 17.89 ft, MLW 8.73 ft, MLLW 6.60 ft STND, GT 20.54 ft). Refreshed with each nightly build; the marine-weather snapshot time below shows the latest fetch.</p>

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
      <p style="color:var(--muted);font-size:0.9rem;">Nikiski has no dedicated public harbor webcam. These free, publicly viewable FAA WeatherCams overlook Nikiski and adjacent Kenai airspace and Cook Inlet (link only &mdash; images belong to their owners and are not embedded or rehosted):</p>
      <ul class="news-list">
        <li><a href="https://weathercams.faa.gov/map/-151.3186,60.7136,9/cameraSite/140/summary/camera" rel="noopener">FAA WeatherCams &mdash; Nikiski, AK (site 140)</a> (free public aviation weather cameras overlooking the Nikiski/Cook Inlet corridor; link only)</li>
        <li><a href="https://weathercams.faa.gov/map/-151.245,60.573,9/cameraSite/148/summary/camera" rel="noopener">FAA WeatherCams &mdash; Kenai, AK (site 148)</a> (free public aviation weather cameras ~13 miles south at Kenai; link only)</li>
      </ul>
      <p class="actions">
        <a class="btn btn-ghost" href="https://www.windy.com/60.6833/-151.3980" rel="noopener">View on Windy</a>
        <a class="btn btn-ghost" href="https://www.weather.gov/afc/" rel="noopener">NWS Anchorage</a>
        <a class="btn btn-ghost" href="https://www.ndbc.noaa.gov/" rel="noopener">NOAA NDBC</a>
        <a class="btn btn-ghost" href="https://marine.weather.gov/" rel="noopener">NWS Marine Weather</a>
      </p>
    </section>

    <section id="nikiski-notes" aria-labelledby="nikiski-notes-heading">
      <h2 id="nikiski-notes-heading">Nikiski boater &amp; shore notes (official links)</h2>
      <ul class="news-list">
        <li><a href="https://nauticalcharts.noaa.gov/publications/coast-pilot/files/cp9/CPB9_C04_WEB.pdf" rel="noopener">NOAA U.S. Coast Pilot 9, Chapter 4 (PDF)</a>: official Cook Inlet, East Foreland, Nikiski wharves, winter ice, shoal, and VHF Securit&eacute; procedures.</li>
        <li><a href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA ENC chart viewer</a> (we link to NOAA&rsquo;s viewer and do not host charts).</li>
        <li><a href="https://dnr.alaska.gov/parks/aspunits/kenai/captcook.htm" rel="noopener">Captain Cook State Recreation Area (Alaska DNR)</a>: Cook Inlet shoreline access, camping, and trails north of Nikiski.</li>
        <li><a href="https://dnr.alaska.gov/parks/aspunits/kenai/bishopcreek.htm" rel="noopener">Bishop Creek Day Use Area (Alaska DNR)</a>: tidal creek access along the North Kenai Road corridor.</li>
        <li><a href="https://www.adfg.alaska.gov/index.cfm?adfg=fishingSportBoatingAccessSouthcentral.stormyLake" rel="noopener">ADF&amp;G Stormy Lake boat launch</a>: freshwater boating access inside Captain Cook SRA (~9 miles north of Nikiski).</li>
        <li><a href="https://www.adfg.alaska.gov/index.cfm?adfg=commercialbyareauci.main" rel="noopener">ADF&amp;G commercial fisheries &mdash; Upper Cook Inlet</a> and <a href="https://www.adfg.alaska.gov/index.cfm?adfg=commercialbyareacookinlet.main" rel="noopener">Cook Inlet commercial overview</a>.</li>
        <li><a href="https://nprsa.kpb.us/facilities/" rel="noopener">North Peninsula Recreation Service Area (NPRSA)</a>: Nikiski Pool &amp; Community Recreation Center facilities.</li>
        <li><a href="https://www.kpb.us/community-services/emergency-services/fire-ems/nikiski-fire" rel="noopener">Nikiski Fire Department (Kenai Peninsula Borough)</a>: local fire &amp; EMS service area.</li>
      </ul>
    </section>

{directory_html("nikiski", "../")}

{local_news_html("nikiski", "Nikiski, AK")}

{signup_html("Nikiski, AK", "../", "nikiski")}

{affiliate_html()}
{ads_placeholder_html()}

    {others}

    <section class="sources">
      <h2>Sources</h2>
      <ul>
        <li>NOAA CO-OPS station <a href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9455760" rel="noopener">9455760 &mdash; Nikiski, Upper Cook Inlet</a> (NWLON primary harmonic reference station, SHEF NKTA2; lat 60.6833, lng -151.398; 2012&ndash;2016 epoch datums accepted Jun 14 2018; MDAPI verified 2026-12-23)</li>
        <li>NOAA CO-OPS current predictions: <a href="https://tidesandcurrents.noaa.gov/noaacurrents/predictions?id=COI0801_7" rel="noopener">COI0801 Tesoro Pier, N of (bin 7, 15 ft depth)</a>, Cook Inlet 2008 current survey; harmonic predictions only, not live observations</li>
        <li>Predictions API: <code>api.tidesandcurrents.noaa.gov/api/prod/datagetter</code> (product=predictions and currents_predictions)</li>
        <li>NOAA U.S. Coast Pilot 9, Chapter 4 (20 Dec 2026 edition): East Foreland, Nikiski wharves, winter ice guidelines, 7-mile offshore shoal, and VHF Securit&eacute; reporting procedures</li>
        <li>NWS coastal waters forecast zones PKZ740 (Cook Inlet North of Kalgin Island) and PKZ742 (Cook Inlet Kalgin Island to Point Bede) from tgftp.nws.noaa.gov</li>
        <li>NDBC observations: NKTA2 Nikiski (NOAA 9455760), KNXA2 Kenai, 46108 Lower Cook Inlet wave buoy (AOOS)</li>
        <li>Webcams: FAA WeatherCams Nikiski (site 140) and Kenai (site 148) &mdash; free public links only, not embedded or rehosted</li>
        <li>Directory: <code>data/businesses.csv</code> rows for port_slug=nikiski (local Nikiski industrial docks, public access &amp; shore services plus clearly labeled nearest-in-Kenai/Soldotna processors and marine trades), verified 2026-12-23</li>
      </ul>
    </section>
  </main>
{footer_html("../")}
</body>
</html>
"""
(ROOT / "pages/nikiski-tides.html").write_text(page)
print("wrote pages/nikiski-tides.html:", len(page), "bytes")
