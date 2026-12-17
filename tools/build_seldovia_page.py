#!/usr/bin/env python3
"""One-off builder for pages/seldovia-tides.html (2026-12-16). Writes a skeleton with the
tide-tables / current-tables / marine-forecast blocks as placeholders; run
refresh_live_pages.py seldovia afterwards to fill them from NOAA/NWS/NDBC. Never invents data."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from directory_snippets import (affiliate_html, ads_placeholder_html, directory_html, local_news_html, signup_html, sponsor_html, footer_html, nav_html)

ROOT = Path(__file__).resolve().parent.parent
URL = "https://pacifictides-ak.github.io/pages/seldovia-tides.html"
TITLE = "Seldovia AK Tides — Seldovia Small Boat Harbor, City Dock &amp; Kachemak Bay (NOAA 9455500) | Pacific Tides"
DESC = ("Free Seldovia, Alaska tide tables from NOAA 9455500 and Seldovia Bay current predictions, plus Kachemak Bay marine forecasts, "
        "City Dock and harbor webcams, haul-out tide rules, and a verified harbor, fuel, ferry and shore directory.")

# other-alaska-ports list: copy from an existing page, add Seldovia after Homer
kenai = (ROOT/"pages/kenai-tides.html").read_text()
others = re.search(r'<section class="other-alaska-ports".*?</section>', kenai, re.S).group(0)
others = others.replace('<li><a href="seldovia-tides.html">Seldovia tides</a></li>\n', '')
others = others.replace('        <li><a href="homer-tides.html">Homer tides</a></li>\n',
                        '        <li><a href="homer-tides.html">Homer tides</a></li>\n        <li><a href="seldovia-tides.html">Seldovia tides</a></li>\n')
assert "seldovia-tides.html" in others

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
      "name": "Seldovia AK Tides — Seldovia Small Boat Harbor, City Dock & Kachemak Bay (NOAA 9455500) | Pacific Tides",
      "description": "{DESC}",
      "isPartOf": {{ "@id": "https://pacifictides-ak.github.io/#website" }},
      "about": {{ "@id": "{URL}#dataset" }}
    }},
    {{
      "@type": "BreadcrumbList",
      "itemListElement": [
        {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "https://pacifictides-ak.github.io/" }},
        {{ "@type": "ListItem", "position": 2, "name": "Seldovia tides", "item": "{URL}" }}
      ]
    }},
    {{
      "@type": "Dataset",
      "@id": "{URL}#dataset",
      "name": "Seldovia AK tide predictions (NOAA 9455500)",
      "description": "High and low tide predictions for Seldovia, Alaska (Seldovia Bay, Kachemak Bay). Informational only; not for navigation.",
      "creator": {{ "@type": "Organization", "name": "NOAA Center for Operational Oceanographic Products and Services (CO-OPS)" }},
      "license": "https://www.commerce.gov/page/license-noaa-data",
      "identifier": "9455500",
      "url": "{URL}",
      "isBasedOn": "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter",
      "spatialCoverage": {{ "@type": "Place", "name": "Seldovia Bay, Kachemak Bay, Alaska",
        "geo": {{ "@type": "GeoCoordinates", "latitude": 59.4405, "longitude": -151.7199 }} }}
    }}
  ]
}}
  </script>
  <link rel="stylesheet" href="../style.css">
</head>
<body class="port port-seldovia">
{nav_html("../")}
  <main class="wrap">
    <p class="crumb"><a href="../index.html">Directory</a> / Southcentral Alaska / Seldovia, AK</p>
    <h1>Seldovia tides — small boat harbor, City Dock &amp; Kachemak Bay</h1>
    <p class="lede">
      High and low tides for the coming week from NOAA station
      <strong>9455500</strong> (Seldovia &mdash; 59.4405, -151.7199), a long-running NOAA water-level station on the City Dock in Seldovia Bay.
      Times are local (AKST/AKDT). Heights are feet above Mean Lower Low Water (MLLW).
      Seldovia sits on the south shore of Kachemak Bay and has no road connection to the rest of Alaska: it is reached by boat, ferry, or air.
      The small boat harbor stays ice-free year-round. Seldovia is also the reference station NOAA uses for several upper Cook Inlet tide stations, including the Kenai City Pier.
    </p>

    <section class="seldovia-callout" aria-labelledby="sel-callout-heading">
      <h2 id="sel-callout-heading">Tide, haul-out &amp; harbor notes</h2>
      <p><strong>Big tides are coming Christmas week.</strong> In the NOAA predictions fetched 2026-12-16, the largest swing comes on <strong>Friday, December 25, 2026</strong>:
      a <strong>22.3 ft</strong> high at <strong>2:57 PM</strong> followed by a <strong>&minus;4.8 ft</strong> low at <strong>9:32 PM</strong>, a drop of about <strong>27 ft</strong> in under seven hours.
      A matching &minus;4.8 ft low falls the evening before, at <strong>8:46 PM on December 24</strong>. Expect strong flood and ebb in Seldovia Bay and the Kachemak Bay entrance those days.
      NOAA&rsquo;s Seldovia Bay current-prediction station COI0513 (bin 5, a 2005 survey site) shows maximum flood of about <strong>2.1 kt</strong> on December 25 at 12:37 AM.</p>
      <p><strong>City haul-out needs a 15.5 ft tide &mdash; and is closed for winter.</strong> The City of Seldovia&rsquo;s FY2026 fee schedule sets a <strong>15.5 ft minimum tide</strong> for boat-yard haul-outs and launches,
      requires 24 hours&rsquo; notice, and says the City <strong>will not haul out or launch vessels from mid-October through mid-April</strong> unless emergency rates apply
      (<a href="https://storage.googleapis.com/wzukusers/user-34471240/documents/97c62d39ad804dcfa99c61cd4cb174ee/FY2026%20Fee%20Schedule%20Amended.pdf" rel="noopener">City fee schedule, PDF</a>). Schedule through the City Office, 907-234-7643.</p>
      <p><strong>Fuel and repairs.</strong> There is no floating fuel dock in the small boat harbor. National Fisherman&rsquo;s port guide lists <strong>Seldovia Fuel &amp; Lube</strong> (907-234-7622, VHF 16) as the area fuel supplier,
      and says repairs in Seldovia are minor with major work in Homer, across Kachemak Bay. The City-owned seafood dock and plant behind it are not in operation, so there is no shore plant in town; the nearest buyers are in Homer.</p>
      <p><strong>Kachemak Bay weather.</strong> Seldovia&rsquo;s waters fall in NWS zone <strong>PKZ741 Kachemak Bay</strong>. The forecast text often calls out stronger wind and bigger seas in the outer bay than in the inner bay. Outside Kachemak Bay the zone is <strong>PKZ742</strong>.</p>
      <p style="color:var(--muted);font-size:0.9rem;">Computed from NOAA CO-OPS hi/lo and current predictions (fetched 2026-12-16 AKST), the City of Seldovia FY2026 fee schedule amended 12/15/2026, and the National Fisherman Pilothouse Guide. Not for navigation. The nightly refresh updates the tables below but not this paragraph&rsquo;s dated figures.</p>
    </section>

    <p class="actions">
      <a class="btn" href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9455500" rel="noopener">Official NOAA predictions</a>
      <a class="btn btn-ghost" href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9455500" rel="noopener">Station home</a>
      <a class="btn btn-ghost" href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA chart viewer</a>
      <a class="btn btn-ghost" href="https://www.windy.com/59.4405/-151.7199" rel="noopener">View on Windy</a>
    </p>

    <aside class="notice">
      <strong>Not for navigation. Not official.</strong> We copy the tide times and heights below from NOAA CO-OPS predictions for convenience. Always check
      <a href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9455500" rel="noopener">NOAA Tides &amp; Currents</a>
      and current NOAA charts before you work or play on the water. Pacific Tides is not affiliated with or endorsed by NOAA or the National Weather Service.
    </aside>

{sponsor_html("Seldovia, AK", "../")}

    <section class="tide-tables">
    </section>

    <p style="color:var(--muted);font-size:0.9rem;">Tide data: NOAA CO-OPS station 9455500 (Seldovia, NWLON), predictions (hi/lo, MLLW, local standard/daylight time). Refreshed with each nightly build; the marine-weather snapshot time below shows the latest fetch.</p>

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
      <ul class="news-list">
        <li><a href="https://www.webcoos.org/cameras/seldovia_dock/" rel="noopener">WebCOOS &mdash; Seldovia City Dock camera</a> (free public live view over Seldovia Bay from the City Dock, beside the NOAA tide gauge; operated by the Alaska Ocean Observing System and partners; link only, not embedded or rehosted)</li>
        <li><a href="https://www.webcoos.org/cameras/kasitsna_dock/" rel="noopener">WebCOOS &mdash; Kasitsna Bay Laboratory Dock camera</a> (free public view across the bay at the NOAA Kasitsna Bay Lab; link only)</li>
        <li><a href="https://www.seldovia.com/about-our-community/webcams-around-seldovia/" rel="noopener">Seldovia.com webcam page</a> (community portal that lists the harbor and City Dock cameras; link only)</li>
      </ul>
      <p class="actions">
        <a class="btn btn-ghost" href="https://www.windy.com/59.4405/-151.7199" rel="noopener">View on Windy</a>
        <a class="btn btn-ghost" href="https://www.weather.gov/afc/" rel="noopener">NWS Anchorage</a>
        <a class="btn btn-ghost" href="https://www.ndbc.noaa.gov/" rel="noopener">NOAA NDBC</a>
        <a class="btn btn-ghost" href="https://marine.weather.gov/" rel="noopener">NWS Marine Weather</a>
      </p>
    </section>

    <section id="seldovia-notes" aria-labelledby="sel-notes-heading">
      <h2 id="sel-notes-heading">Seldovia boater notes (official links)</h2>
      <ul class="news-list">
        <li><a href="https://www.cityofseldovia.com/" rel="noopener">City of Seldovia</a>: council packets, harbor and fee-schedule updates, and notices. City Office 907-234-7643 (245 Dock Street); Harbormaster 907-234-7886, VHF 16 &amp; 10.</li>
        <li><a href="https://storage.googleapis.com/wzukusers/user-34471240/documents/97c62d39ad804dcfa99c61cd4cb174ee/FY2026%20Fee%20Schedule%20Amended.pdf" rel="noopener">City fee schedule FY2026 (PDF, amended 12/15/2026)</a>: transient moorage, gridiron, City Dock crane permits, haul-out and boat-yard fees.</li>
        <li><a href="https://www.nationalfisherman.com/pilothouse-guide/seldovia" rel="noopener">National Fisherman Pilothouse Guide &mdash; Seldovia</a>: harbor layout (about 149 berths, repair grid, fish-cleaning float), City Pier, fuel and medical contacts.</li>
        <li><a href="https://dot.alaska.gov/stwdmno/ports/assets/pdf/directory/directory.pdf" rel="noopener">Alaska Harbor Directory (State DOT&amp;PF, PDF)</a>: Seldovia Boat Harbor entry (2018; confirm rates and services with the Harbormaster).</li>
        <li><a href="https://www.cityofseldovia.com/camping" rel="noopener">City of Seldovia camping</a> (Outside Beach and RV Park).</li>
        <li><a href="https://www.adfg.alaska.gov/index.cfm?adfg=fishingSportByArea.main" rel="noopener">ADF&amp;G sport fishing by area</a> and <a href="https://www.adfg.alaska.gov/index.cfm?adfg=commercialbyareakenai.main" rel="noopener">commercial fisheries, Cook Inlet</a>.</li>
        <li><a href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA ENC chart viewer</a> (we link to NOAA&rsquo;s viewer and do not host charts).</li>
      </ul>
    </section>

{directory_html("seldovia", "../")}

{local_news_html("seldovia", "Seldovia, AK")}

{signup_html("Seldovia, AK", "../", "seldovia")}

{affiliate_html()}
{ads_placeholder_html()}

    {others}

    <section class="sources">
      <h2>Sources</h2>
      <ul>
        <li>NOAA CO-OPS station <a href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9455500" rel="noopener">9455500 &mdash; Seldovia</a> (NWLON; lat 59.4405, lng -151.7199; MDAPI station metadata re-verified 2026-12-16)</li>
        <li>NOAA CO-OPS current predictions: <a href="https://tidesandcurrents.noaa.gov/noaacurrents/predictions?id=COI0513_5" rel="noopener">COI0513 Seldovia (bin 5)</a>, Cook Inlet 2005 current survey; harmonic predictions only, not live observations</li>
        <li>Predictions API: <code>api.tidesandcurrents.noaa.gov/api/prod/datagetter</code> (product=predictions and currents_predictions)</li>
        <li>NWS coastal waters forecast zones PKZ741 Kachemak Bay and PKZ742 Cook Inlet Kalgin Island to Point Bede (zone lookup via api.weather.gov; forecast text from tgftp.nws.noaa.gov)</li>
        <li>NDBC observations: OVIA2 Seldovia (NOAA 9455500), FILA2 Flat Island Light, 46108 Lower Cook Inlet buoy (AOOS)</li>
        <li>City of Seldovia <a href="https://www.cityofseldovia.com/" rel="noopener">website</a>, camping page, FY2026 fee schedule; <a href="https://www.nationalfisherman.com/pilothouse-guide/seldovia" rel="noopener">National Fisherman Pilothouse Guide</a>; Seldovia Chamber of Commerce <a href="https://www.youotterbehere.com/member-directory/" rel="noopener">member directory</a>; <a href="https://www.seldovia.com/" rel="noopener">Seldovia.com</a>; SVT Health &amp; Wellness; USPS locator (checked 2026-12-16)</li>
        <li>Webcams: WebCOOS (AOOS / SECOORA) City Dock and Kasitsna Bay cameras, link only</li>
        <li>Directory: <code>data/businesses.csv</code> rows for port_slug=seldovia, each with its public source URL (verified 2026-12-16)</li>
      </ul>
    </section>
  </main>
{footer_html("../")}
</body>
</html>
"""
(ROOT/"pages/seldovia-tides.html").write_text(page)
print("wrote", len(page))
