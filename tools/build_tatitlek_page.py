#!/usr/bin/env python3
"""One-off builder for pages/tatitlek-tides.html (2026-12-21). Writes a skeleton with the
tide-tables / current-tables / marine-forecast blocks as placeholders; run
refresh_live_pages.py tatitlek afterwards to fill them from NOAA/NWS/NDBC. Never invents data."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from directory_snippets import (affiliate_html, ads_placeholder_html, directory_html, local_news_html, signup_html, sponsor_html, footer_html, nav_html)

ROOT = Path(__file__).resolve().parent.parent
URL = "https://pacifictides-ak.github.io/pages/tatitlek-tides.html"
TITLE = "Tatitlek AK Tides — Busby Island, Tatitlek Narrows &amp; Valdez Arm (NOAA 9454374) | Pacific Tides"
DESC = ("Free Tatitlek, Alaska tide tables from NOAA 9454374 (Busby Island) and nearby Finski Point current predictions (PWS0744), plus NWS Valdez Arm &amp; Prince William Sound forecasts, "
        "Bligh Reef Light, West Orca Bay &amp; Potato Point buoys, FAA WeatherCams Tatitlek, Coast Pilot 9 Narrows notes, AMHS/AAT access, and a 30-row marine and shore directory.")

cb = (ROOT/"pages/chenega-bay-tides.html").read_text(encoding="utf-8")
others = re.search(r'<section class="other-alaska-ports".*?</section>', cb, re.S).group(0)
others = others.replace('        <li><a href="tatitlek-tides.html">Tatitlek tides</a></li>\n', '')
assert '        <li><a href="chenega-bay-tides.html">Chenega Bay tides</a></li>\n' in others
others = others.replace(
    '        <li><a href="chenega-bay-tides.html">Chenega Bay tides</a></li>\n',
    '        <li><a href="chenega-bay-tides.html">Chenega Bay tides</a></li>\n        <li><a href="tatitlek-tides.html">Tatitlek tides</a></li>\n'
)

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
      "name": "Tatitlek AK Tides — Busby Island, Tatitlek Narrows & Valdez Arm (NOAA 9454374) | Pacific Tides",
      "description": "{DESC}",
      "isPartOf": {{ "@id": "https://pacifictides-ak.github.io/#website" }},
      "about": {{ "@id": "{URL}#dataset" }}
    }},
    {{
      "@type": "BreadcrumbList",
      "itemListElement": [
        {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "https://pacifictides-ak.github.io/" }},
        {{ "@type": "ListItem", "position": 2, "name": "Prince William Sound overview", "item": "https://pacifictides-ak.github.io/pages/prince-william-sound-tides.html" }},
        {{ "@type": "ListItem", "position": 3, "name": "Tatitlek tides", "item": "{URL}" }}
      ]
    }},
    {{
      "@type": "Dataset",
      "@id": "{URL}#dataset",
      "name": "Tatitlek AK tide predictions (NOAA 9454374, Busby Island)",
      "description": "High and low tide predictions for Tatitlek, Alaska (Busby Island, Valdez Arm, Prince William Sound). Informational only; not for navigation.",
      "creator": {{ "@type": "Organization", "name": "NOAA Center for Operational Oceanographic Products and Services (CO-OPS)" }},
      "license": "https://www.commerce.gov/page/license-noaa-data",
      "identifier": "9454374",
      "url": "{URL}",
      "isBasedOn": "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter",
      "spatialCoverage": {{ "@type": "Place", "name": "Busby Island, near Tatitlek, Prince William Sound, Alaska",
        "geo": {{ "@type": "GeoCoordinates", "latitude": 60.8983, "longitude": -146.782 }} }}
    }}
  ]
}}
  </script>
  <link rel="stylesheet" href="../style.css">
</head>
<body class="port port-tatitlek">
{nav_html("../")}
  <main class="wrap">
    <p class="crumb"><a href="../index.html">Directory</a> / Southcentral Alaska / <a href="prince-william-sound-tides.html">Prince William Sound</a> / Tatitlek, AK</p>
    <h1>Tatitlek tides — Busby Island, Tatitlek Narrows &amp; Valdez Arm</h1>
    <p class="lede">
      High and low tides for the coming week from NOAA station
      <strong>9454374</strong> (Busby Island &mdash; 60.8983, -146.782, ~6.7 km WNW of Tatitlek; subordinate station referred to Valdez 9454240: high and low water &minus;2 min, height ratio &times;0.98, per NOAA MDAPI; NOAA chart 16707),
      plus tidal currents from the nearest harmonic station, NOAA <strong>PWS0744</strong> (Finski Point, Valdez Arm, default bin 19 at 13 ft).
      Times are local (AKST/AKDT). Heights are feet above Mean Lower Low Water (MLLW).
      Tatitlek is a Chugach Alutiiq village on the northeast shore of Tatitlek Narrows in eastern Prince William Sound,
      about 22 nautical miles southeast of Valdez and 50 nautical miles northwest of Cordova per AMHS. It has no road link and is reached by boat, ferry or air.
    </p>

    <section class="tatitlek-callout" aria-labelledby="tat-callout-heading">
      <h2 id="tat-callout-heading">Tatitlek Narrows shoal, dock access &amp; the Christmas Eve tide swing</h2>
      <p><strong>Tatitlek Narrows &amp; anchorages.</strong> NOAA Coast Pilot 9 (chapter 4, &para;&para;423&ndash;428) describes Tatitlek Narrows as marked with daybeacons with general depths of about 4 fathoms,
      except for a <strong>dangerous 8-foot midchannel shoal</strong> about 400 yards south-southeast of Daybeacon 4 (60&deg;51&prime;55&Prime;N, 146&deg;42&prime;20&Prime;W). The channel is narrow with foul ground on both sides; local knowledge is advisable.
      Anchorages are listed 0.3&ndash;0.4 NM off the northeast shore southeast of Black Point (12&ndash;16 fathoms, sticky bottom), and for larger vessels between Busby Island and Black Point (~30 fathoms, fair holding).
      Nearby Virgin Bay has a long reef bare at low water on its north entrance side; Ellamar has a ruined wharf with small-craft shelter south of the ruins; Galena Bay offers secure anchorage behind the west entrance point (5&ndash;9 fathoms, sticky bottom).</p>
      <p><strong>Christmas Eve tide swing &amp; currents.</strong> In NOAA predictions fetched 2026-12-21, the largest drop over the next two weeks falls on <strong>Thursday, December 24, 2026</strong>:
      a <strong>14.9 ft</strong> high at <strong>12:43 PM</strong> followed by a <strong>&minus;3.2 ft</strong> low at <strong>7:37 PM</strong>, an <strong>18.2 ft swing</strong> in about seven hours.
      NOAA classifies nearby <strong>PWS0738</strong> (Tatitlek Narrows, 6.6 km) and the five closest PCT sites (Busby Island WNW, Bligh Island/Porcupine Point, Rocky Point, Fish Bay, Ship Channel W of Bligh Island) as &ldquo;weak and variable&rdquo; with no predictions published.
      The table below therefore shows <strong>PWS0744</strong> (Finski Point, Valdez Arm, 21.3 km W; bin 19, 13 ft depth), where flood sets 323&deg; and ebb 140&deg; with gentle velocities around 0.9 kt peak.</p>
      <p><strong>Dock, ferry &amp; air access.</strong> The Alaska DOT&amp;PF 2022 shore-facilities report lists Tatitlek Dock (#0183) as a 40&times;515-ft concrete panel dock with a 21&times;600-ft approach trestle and two 18&times;130-ft tidal ramps, built in 1995 and owned by North Pacific Rim Housing Authority since 1999.
      AMHS serves Tatitlek (terminal TAT, 800-642-0066) and notes there are no visitor services in the village.
      Alaska Air Transit flies Anchorage (Merrill Field)&ndash;Tatitlek on Mondays and Thursdays (schedule effective Nov 8, 2026). Confirm dock conditions with the Tatitlek Village IRA Council (907-325-2311). The nearest public fuel docks, haul-outs, stores and seafood processors are in Valdez and Cordova.</p>
      <p style="color:var(--muted);font-size:0.9rem;">Computed from NOAA CO-OPS hi/lo and current predictions (fetched 2026-12-21 AKST), NOAA Coast Pilot 9 chapter 4, Alaska DOT&amp;PF 2022 AMHS shore facilities report, AMHS, Alaska Air Transit and Chugachmiut. Not for navigation. The nightly refresh updates the tables below but not this paragraph&rsquo;s dated figures.</p>
    </section>

    <p class="actions">
      <a class="btn" href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9454374" rel="noopener">Official NOAA predictions</a>
      <a class="btn btn-ghost" href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9454374" rel="noopener">Station home</a>
      <a class="btn btn-ghost" href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA chart viewer</a>
      <a class="btn btn-ghost" href="https://www.windy.com/60.865/-146.679?60.865,-146.679,10" rel="noopener">View on Windy</a>
    </p>

    <aside class="notice">
      <strong>Not for navigation. Not official.</strong> We copy the tide times and heights below from NOAA CO-OPS predictions for convenience. Always check
      <a href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9454374" rel="noopener">NOAA Tides &amp; Currents</a>
      and current NOAA charts before you work or play on the water. Pacific Tides is not affiliated with or endorsed by NOAA or the National Weather Service.
    </aside>

{sponsor_html("Tatitlek, AK", "../")}

    <section class="tide-tables">
    </section>

    <p style="color:var(--muted);font-size:0.9rem;">Tide data: NOAA CO-OPS station 9454374 (Busby Island), predictions (hi/lo, MLLW, local standard/daylight time). Refreshed with each nightly build; the marine-weather snapshot time below shows the latest fetch.</p>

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
      <p style="color:var(--muted);font-size:0.9rem;">The FAA operates a free public WeatherCams Visual Weather Observation Station at Tatitlek (PAKA, site 264) with a 360&deg; panorama plus north, east, south and west views. FAA WeatherCams hides frames older than 60 minutes after sunset, so during dark winter nights no live loop displays until daylight. Nearest other eastern PWS FAA sites are Valdez (PAVD) and Cordova (PACV). Link only, not embedded or rehosted:</p>
      <ul class="news-list">
        <li><a href="https://weathercams.faa.gov/cameras/cameraSite/264/details/panorama" rel="noopener">FAA WeatherCams &mdash; Tatitlek VWOS (PAKA, site 264)</a> (360&deg; panorama &amp; N/E/S/W views; daytime only during dark winter nights; link only)</li>
        <li><a href="https://weathercams.faa.gov/cameras/cameraSite/411/summary" rel="noopener">FAA WeatherCams &mdash; Valdez Pioneer Field (PAVD, site 411)</a> (north across Valdez Arm; link only)</li>
        <li><a href="https://weathercams.faa.gov/cameras/cameraSite/156/summary" rel="noopener">FAA WeatherCams &mdash; Cordova (PACV, site 156)</a> (southeast across Orca Inlet / eastern Sound; link only)</li>
      </ul>
      <p class="actions">
        <a class="btn btn-ghost" href="https://www.windy.com/60.865/-146.679?60.865,-146.679,10" rel="noopener">View on Windy</a>
        <a class="btn btn-ghost" href="https://www.weather.gov/afc/" rel="noopener">NWS Anchorage</a>
        <a class="btn btn-ghost" href="https://www.ndbc.noaa.gov/" rel="noopener">NOAA NDBC</a>
        <a class="btn btn-ghost" href="https://marine.weather.gov/" rel="noopener">NWS Marine Weather</a>
      </p>
    </section>

    <section id="tatitlek-notes" aria-labelledby="tat-notes-heading">
      <h2 id="tat-notes-heading">Tatitlek boater notes (official links)</h2>
      <ul class="news-list">
        <li><a href="https://nauticalcharts.noaa.gov/publications/coast-pilot/files/cp9/CPB9_C04_WEB.pdf" rel="noopener">NOAA Coast Pilot 9, chapter 4 (PDF)</a>: Tatitlek Narrows (Daybeacon 4 shoal, foul ground), Virgin Bay, Ellamar, Galena Bay and Valdez Arm anchorages.</li>
        <li><a href="https://dot.alaska.gov/amhs/comm/chb_tat.shtml" rel="noopener">Alaska Marine Highway &mdash; Chenega Bay &amp; Tatitlek</a>: terminal TAT; reservations 800-642-0066. <a href="https://dot.alaska.gov/amhs/schedules.shtml" rel="noopener">Current AMHS schedules</a>.</li>
        <li><a href="https://dot.alaska.gov/project_info/docs/2022_AMHS_sc_report/TATITLEK.pdf" rel="noopener">Alaska DOT&amp;PF 2022 Tatitlek Dock report (PDF)</a>: dock dimensions, tidal ramps, tidal datums and owner/tribal contacts.</li>
        <li><a href="https://www.flyaat.com/copy-of-chenega" rel="noopener">Alaska Air Transit &mdash; Tatitlek schedule</a> (Anchorage Merrill Field, Mondays and Thursdays).</li>
        <li><a href="https://www.chugachmiut.org/about-us/about-chugachmiut/service-area/tatitlek/" rel="noopener">Chugachmiut &mdash; Tatitlek</a>: village profile, IRA Council utilities and cultural history.</li>
        <li><a href="https://www.pwsrcac.org/our-team/tatitlek/" rel="noopener">PWS Regional Citizens&rsquo; Advisory Council &mdash; Tatitlek</a>: community profile and representation.</li>
        <li><a href="prince-william-sound-tides.html">Prince William Sound ports overview</a>, <a href="valdez-tides.html">Valdez tides</a>, <a href="cordova-tides.html">Cordova tides</a>, <a href="whittier-tides.html">Whittier tides</a> and <a href="chenega-bay-tides.html">Chenega Bay tides</a>.</li>
        <li><a href="https://www.adfg.alaska.gov/index.cfm?adfg=commercialbyareapws.main" rel="noopener">ADF&amp;G Prince William Sound &amp; Copper River commercial fisheries</a>.</li>
        <li><a href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA ENC chart viewer</a> (charts 16708 Valdez Arm / Port Fidalgo / Tatitlek Narrows and 16707 PWS area; link only).</li>
      </ul>
    </section>

{directory_html("tatitlek", "../")}

{local_news_html("tatitlek", "Tatitlek, AK")}

{signup_html("Tatitlek, AK", "../", "tatitlek")}

{affiliate_html()}
{ads_placeholder_html()}

    {others}

    <section class="sources">
      <h2>Sources</h2>
      <ul>
        <li>NOAA CO-OPS station <a href="https://tidesandcurrents.noaa.gov/stationhome.html?id=9454374" rel="noopener">9454374 &mdash; Busby Island</a> (subordinate to Valdez 9454240: HW/LW &minus;2 min, height ratio &times;0.98; gauge Aug&ndash;Sep 2004; lat 60.8983, lng -146.782; chart 16707; MDAPI verified 2026-12-21)</li>
        <li>NOAA CO-OPS current predictions: <a href="https://tidesandcurrents.noaa.gov/noaacurrents/predictions?id=PWS0744_19" rel="noopener">PWS0744 Finski Point, Valdez Arm (bin 19, depth 13 ft, the NOAA API default)</a>; nearest harmonic station because PWS0738 Tatitlek Narrows is classified as weak and variable with no predictions published</li>
        <li>Predictions API: <code>api.tidesandcurrents.noaa.gov/api/prod/datagetter</code> (product=predictions and currents_predictions)</li>
        <li>NWS coastal waters forecast zones PKZ722 Valdez Arm (water point 60.862, -146.695 off Tatitlek returns PKZ722; village land point returns AKZ735) and PKZ725 Central and Eastern Prince William Sound (forecast text from tgftp.nws.noaa.gov)</li>
        <li>NDBC observations: BLIA2 Bligh Reef Light, 46060 West Orca Bay buoy, POTA2 Potato Point. All three reported within the hour at the 2026-12-21 check.</li>
        <li>NOAA Coast Pilot 9 chapter 4 (&para;&para;423&ndash;428); Alaska DOT&amp;PF 2022 AMHS shore-facilities report for Tatitlek; AMHS Chenega Bay &amp; Tatitlek community page; Chugachmiut clinic &amp; service-area pages; Alaska Air Transit Tatitlek schedule; The Tatitlek Corporation; PWSRCAC; individual business websites (checked 2026-12-21)</li>
        <li>Webcams: FAA WeatherCams Tatitlek VWOS (PAKA, site 264), Valdez Pioneer Field (PAVD, site 411) and Cordova (PACV, site 156), link only</li>
        <li>Directory: <code>data/businesses.csv</code> rows for port_slug=tatitlek, each with its public source URL (verified 2026-12-21)</li>
      </ul>
    </section>
  </main>
{footer_html("../")}
</body>
</html>
"""
(ROOT/"pages/tatitlek-tides.html").write_text(page, encoding="utf-8")
print("wrote pages/tatitlek-tides.html", len(page))
