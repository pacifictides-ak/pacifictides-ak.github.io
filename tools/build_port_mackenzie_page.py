#!/usr/bin/env python3
"""One-off builder for pages/port-mackenzie-tides.html (2026-12-24). Writes a skeleton with
tide-tables / current-tables / marine-forecast blocks as placeholders; run
refresh_live_pages.py port-mackenzie afterwards to fill them from NOAA/NWS/NDBC."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from directory_snippets import (
    affiliate_html, ads_placeholder_html, directory_html, local_news_html,
    signup_html, sponsor_html, footer_html, nav_html
)

ROOT = Path(__file__).resolve().parent.parent
URL = "https://pacifictides-ak.github.io/pages/port-mackenzie-tides.html"
TITLE = "Port MacKenzie AK Tides — Knik Arm, Deep-Draft &amp; Barge Dock Currents (NOAA 9455934) | Pacific Tides"
DESC = ("Free Port MacKenzie, Alaska tide tables from NOAA 9455934 and Knik Arm current predictions (COI0211), "
        "plus Upper Cook Inlet marine forecasts, Coast Pilot 9 ice/shoal/range cautions, FAA webcams, local news, and a verified marine &amp; shore directory.")

src_page = (ROOT / "pages/nikiski-tides.html").read_text(encoding="utf-8")
others = re.search(r'<section class="other-alaska-ports".*?</section>', src_page, re.S).group(0)
if "port-mackenzie-tides.html" not in others:
    others = others.replace(
        '<li><a href="nikiski-tides.html">Nikiski tides</a></li>',
        '<li><a href="port-mackenzie-tides.html">Port MacKenzie tides</a></li>\n        <li><a href="nikiski-tides.html">Nikiski tides</a></li>'
    )
assert "port-mackenzie-tides.html" in others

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
      "name": "Port MacKenzie AK Tides — Knik Arm, Deep-Draft & Barge Dock Currents (NOAA 9455934) | Pacific Tides",
      "description": "{DESC}",
      "isPartOf": {{ "@id": "https://pacifictides-ak.github.io/#website" }},
      "about": {{ "@id": "{URL}#dataset" }}
    }},
    {{
      "@type": "BreadcrumbList",
      "itemListElement": [
        {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "https://pacifictides-ak.github.io/" }},
        {{ "@type": "ListItem", "position": 2, "name": "Port MacKenzie tides", "item": "{URL}" }}
      ]
    }},
    {{
      "@type": "Dataset",
      "@id": "{URL}#dataset",
      "name": "Port MacKenzie AK tide predictions (NOAA 9455934)",
      "description": "High and low tide predictions for Port MacKenzie, Knik Arm, Upper Cook Inlet, Alaska (NOAA harmonic reference station 9455934). Informational only; not for navigation.",
      "creator": {{ "@type": "Organization", "name": "NOAA Center for Operational Oceanographic Products and Services (CO-OPS)" }},
      "license": "https://www.commerce.gov/page/license-noaa-data",
      "identifier": "9455934",
      "url": "{URL}",
      "isBasedOn": "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?station=9455934&product=predictions",
      "temporalCoverage": "2026",
      "spatialCoverage": {{
        "@type": "Place",
        "name": "Port MacKenzie, Knik Arm, Alaska",
        "geo": {{ "@type": "GeoCoordinates", "latitude": 61.2683, "longitude": -149.917 }}
      }},
      "isAccessibleForFree": true
    }}
  ]
}}
  </script>
  <link rel="stylesheet" href="../style.css">
</head>
<body class="port port-port-mackenzie">
{nav_html("../")}
  <main class="wrap">
    <p class="crumb"><a href="../index.html">Directory</a> / Southcentral Alaska / Port MacKenzie, AK</p>
    <h1>Port MacKenzie tides &mdash; Knik Arm, deep-draft &amp; barge dock</h1>
    <p class="lede">
      High and low tides for the coming week from NOAA station
      <strong>9455934</strong> (Port MacKenzie, Knik Arm &mdash; 61.2683, -149.917; harmonic reference station, great diurnal range <strong>29.1 ft</strong>, mean range <strong>26.15 ft</strong>, 1983&ndash;2001 tidal epoch).
      Times are local (AKST/AKDT). Heights are feet above Mean Lower Low Water (MLLW).
      Operated by the Matanuska-Susitna Borough on the north side of Knik Arm &mdash; roughly 2.2 miles north-northeast of Point Woronzof across from Anchorage &mdash; Port MacKenzie is a deep-draft industrial and barge port serving bulk cargo, timber, energy, and heavy project freight.
    </p>

    <section class="port-mackenzie-callout" aria-labelledby="pm-callout-heading">
      <h2 id="pm-callout-heading">Tide, current, ice &amp; dock notes (Coast Pilot 9 &amp; MSB)</h2>
      <p><strong>38-foot Christmas-week swing.</strong> In NOAA predictions fetched 2026-12-24, Port MacKenzie swings <strong>38.1 ft</strong> across the week from a <strong>&minus;5.29 ft</strong> low early <strong>Friday, December 25, 2026 at 1:57 AM</strong> to a <strong>+32.84 ft</strong> high that evening at <strong>7:59 PM</strong>.
      At <strong>Port MacKenzie (COI0211, bin 7, 13 ft depth)</strong>, peak predicted current reaches <strong>1.32 kt flood</strong> (018&deg; NNE) on Saturday, December 26 at 4:42 AM and <strong>2.31 kt ebb</strong> (193&deg; SSW) on Friday, December 25 at 10:58 PM (subordinate to COI0301 bin 9).
      Historic gauge note: NOAA station 9455934 was occupied 2001-05-22 to 2002-08-23 and still publishes harmonic predictions; for live water levels across Knik Arm, check Anchorage (NOAA <code>9455920</code>) and the Anchorage PORTS&reg; voice line (866-257-6787).</p>
      <p><strong>Deep-draft &amp; barge docks &mdash; no public small-boat harbor.</strong> Per the Matanuska-Susitna Borough, Port MacKenzie operates a <strong>1,200-ft deep-draft dock</strong> (470-ft trestle with 120,000 lb axle load limit, <strong>&minus;60 ft MLLW</strong>, Panamax &amp; Cape Class, 3-phase power, quick-release hooks with power capstans) and a <strong>500-ft sheet-pile barge dock</strong> (372 ft usable face, 14.7-acre gravel pad at 1,000 psf, <strong>&minus;20 ft MLLW</strong>). There is no public small-craft moorage basin or retail fuel dock; vessels contact Port Operations Manager David Griffin (<code>david.griffin@matsugov.us</code>).</p>
      <p><strong>Winter ice, mudflats &amp; range cautions.</strong> Per NOAA U.S. Coast Pilot 9, Chapter 4 (20 Dec 2026 edition), if extreme ice conditions preclude safe berth operations at Nikiski, Drift River, Port MacKenzie, or the Port of Anchorage, the <strong>Coast Guard COTP may terminate cargo operations or close the terminal or port</strong>. Upper Knik Arm is congested with ice packs in winter.
      A broad mudflat lines the shore west of Point MacKenzie (5.5 mi off the Susitna River mouth, narrowing east to meet the shore at Point MacKenzie). When approaching via the <strong>Point Woronzof Range</strong>, favor the south side to keep clear of Susitna Flats; limit the <strong>Fire Island Range</strong> to higher tide stages, favoring the southeast side to stay clear of Knik Arm Shoal. Mariners report steering ~10&deg; off desired course past Knik Arm Shoal due to cross currents, and survey vessel <em>McArthur</em> measured currents of <strong>5 knots</strong> at anchorages near Point MacKenzie.</p>
      <p><strong>Rail extension &amp; upland capacity.</strong> The Port District spans 9,033 acres (DOT&amp;PF 2024 flyer notes 7,500 upland acres and 15 dockside laydown acres) with a 7,000 sq ft terminal building (offices, conference room, showers, kitchenette). In October 2026, the Mat-Su Sentinel reported a $249 million federal grant reviving the stalled 32-mile Port MacKenzie Rail Extension linking tidewater to the Alaska Railroad mainline.</p>
    </section>

    <p class="actions">
      <a class="btn" href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9455934" rel="noopener">Official NOAA predictions</a>
      <a class="btn btn-ghost" href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9455934" rel="noopener">Station home</a>
      <a class="btn btn-ghost" href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA chart viewer</a>
      <a class="btn btn-ghost" href="https://www.windy.com/61.2683/-149.9170" rel="noopener">View on Windy</a>
    </p>

    <aside class="notice">
      <strong>Not for navigation. Not official.</strong> We copy the tide times and heights below from NOAA CO-OPS predictions for convenience. Always check
      <a href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9455934" rel="noopener">NOAA Tides &amp; Currents</a>
      and current NOAA charts before you work or play on the water. Pacific Tides is not affiliated with or endorsed by NOAA or the National Weather Service.
    </aside>

{sponsor_html("Port MacKenzie, AK", "../")}

    <section class="tide-tables">
    </section>

    <p style="color:var(--muted);font-size:0.9rem;">Tide data: NOAA CO-OPS station 9455934 (Port MacKenzie, Knik Arm; harmonic reference station; epoch 1983&ndash;2001 accepted May 8, 2003: MHHW 37.13 ft, MHW 36.41 ft, MSL 24.28 ft, MLW 10.26 ft, MLLW 8.03 ft STND, GT 29.1 ft). Refreshed with each nightly build; the marine-weather snapshot time below shows the latest fetch.</p>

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
      <p style="color:var(--muted);font-size:0.9rem;">Port MacKenzie has no dedicated public harbor webcam. These free, publicly viewable FAA WeatherCams overlook the Knik Arm, Anchorage, and Mat-Su aviation corridors near Point MacKenzie (link only &mdash; images belong to their owners and are not embedded or rehosted):</p>
      <ul class="news-list">
        <li><a href="https://weathercams.faa.gov/map/-149.844,61.2135,9/cameraSite/1112/summary/camera" rel="noopener">FAA WeatherCams &mdash; Merrill Field, Anchorage (PAMR, site 1112)</a> (free public aviation weather cameras ~4 miles SE across Knik Arm; link only)</li>
        <li><a href="https://weathercams.faa.gov/map/-149.5113,61.4161,9/cameraSite/259/summary/camera" rel="noopener">FAA WeatherCams &mdash; Birchwood, AK (PABV, site 259)</a> (free public aviation weather cameras along upper Knik Arm NE of Port MacKenzie; link only)</li>
        <li><a href="https://weathercams.faa.gov/map/-149.54895,61.571426,9/cameraSite/177/summary/camera" rel="noopener">FAA WeatherCams &mdash; Wasilla, AK (PAWS, site 177)</a> (free public aviation weather cameras in the Mat-Su Valley north of the port; link only)</li>
      </ul>
      <p class="actions">
        <a class="btn btn-ghost" href="https://www.windy.com/61.2683/-149.9170" rel="noopener">View on Windy</a>
        <a class="btn btn-ghost" href="https://www.weather.gov/afc/" rel="noopener">NWS Anchorage</a>
        <a class="btn btn-ghost" href="https://www.ndbc.noaa.gov/" rel="noopener">NOAA NDBC</a>
        <a class="btn btn-ghost" href="https://marine.weather.gov/" rel="noopener">NWS Marine Weather</a>
      </p>
    </section>

    <section id="pm-notes" aria-labelledby="pm-notes-heading">
      <h2 id="pm-notes-heading">Port MacKenzie operator &amp; regulatory notes (official links)</h2>
      <ul class="news-list">
        <li><a href="https://matsugov.us/13880-port" rel="noopener">Matanuska-Susitna Borough &mdash; Port MacKenzie official page</a>: dock specs, terminal building lease info, uplands district, and 2023 selected tariff rates (free time 5 days inbound / 10 days outbound).</li>
        <li><a href="https://matsugov.us/docs/general/24191/Port-MacKenzie-TARIFF-NO-3.pdf" rel="noopener">Port MacKenzie Tariff No. 3 (PDF)</a>: official wharfage, demurrage, and operational rules.</li>
        <li><a href="https://dot.alaska.gov/stwdmno/ports/assets/pdf/Port-MacKenzie-Informational-Flyer-2024.pdf" rel="noopener">Alaska DOT&amp;PF Port MacKenzie Informational Flyer (2024 PDF)</a>: leasing map, year-round ice capability, and upland overview.</li>
        <li><a href="https://nauticalcharts.noaa.gov/publications/coast-pilot/files/cp9/CPB9_C04_WEB.pdf" rel="noopener">NOAA U.S. Coast Pilot 9, Chapter 4 (PDF)</a>: official Cook Inlet, Point MacKenzie, Knik Arm Shoal, Susitna Flats, winter ice guidelines, and COTP closure authority.</li>
        <li><a href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA ENC chart viewer</a> (we link to NOAA&rsquo;s viewer and do not host charts).</li>
        <li><a href="https://www.adfg.alaska.gov/index.cfm?adfg=CommercialByFisherySalmon.main" rel="noopener">ADF&amp;G commercial salmon fisheries</a> and <a href="https://www.fisheries.noaa.gov/alaska/commercial-fishing/permits-and-licenses-issued-alaska" rel="noopener">NOAA Fisheries Alaska permits &amp; licenses</a>.</li>
        <li><a href="https://511.alaska.gov/" rel="noopener">Alaska 511 road conditions</a>: winter road checks for Point MacKenzie Rd and Knik-Goose Bay Rd (highway access north to Wasilla/Parks Hwy).</li>
      </ul>
    </section>

{directory_html("port-mackenzie", "../")}

{local_news_html("port-mackenzie", "Port MacKenzie, AK")}

{signup_html("Port MacKenzie, AK", "../", "port-mackenzie")}

{affiliate_html()}
{ads_placeholder_html()}

    {others}

    <section class="sources">
      <h2>Sources</h2>
      <ul>
        <li>NOAA CO-OPS station <a href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9455934" rel="noopener">9455934 &mdash; Port MacKenzie, Knik Arm</a> (harmonic reference station; lat 61.2683, lng -149.917; occupied 2001-05-22 to 2002-08-23; 1983&ndash;2001 epoch datums accepted May 8, 2003; MDAPI verified 2026-12-24)</li>
        <li>NOAA CO-OPS current predictions: <a href="https://tidesandcurrents.noaa.gov/noaacurrents/predictions?id=COI0211_7" rel="noopener">COI0211 Port MacKenzie (bin 7, 13 ft depth)</a>, subordinate to COI0301 bin 9; harmonic predictions only, not live observations</li>
        <li>Predictions API: <code>api.tidesandcurrents.noaa.gov/api/prod/datagetter</code> (product=predictions and currents_predictions)</li>
        <li>Matanuska-Susitna Borough Port MacKenzie page, Tariff No. 3 PDF, AAHPA public profile (David Griffin), and Alaska DOT&amp;PF 2024 flyer</li>
        <li>NOAA U.S. Coast Pilot 9, Chapter 4 (20 Dec 2026 edition): Point MacKenzie, Knik Arm Shoal, Susitna Flats, Fire Island &amp; Point Woronzof ranges, winter ice &amp; COTP closure rules</li>
        <li>NWS coastal waters forecast zone PKZ740 (Cook Inlet North of Kalgin Island) from tgftp.nws.noaa.gov</li>
        <li>NDBC observations: APMA2 Anchorage Port (across Knik Arm), NKTA2 Nikiski (NOAA 9455760), 46108 Lower Cook Inlet wave buoy (AOOS)</li>
        <li>Webcams: FAA WeatherCams Merrill Field (site 1112), Birchwood (site 259), and Wasilla (site 177) &mdash; free public links only, not embedded or rehosted</li>
        <li>Directory: <code>data/businesses.csv</code> rows for port_slug=port-mackenzie (Port MacKenzie docks/operators plus clearly labeled nearest marine trades, towing, fuel, freight &amp; shore services in Anchorage, Big Lake &amp; Wasilla), verified 2026-12-24</li>
      </ul>
    </section>
  </main>
{footer_html("../")}
</body>
</html>
"""
(ROOT / "pages/port-mackenzie-tides.html").write_text(page, encoding="utf-8")
print("wrote pages/port-mackenzie-tides.html:", len(page), "bytes")
