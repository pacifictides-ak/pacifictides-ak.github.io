#!/usr/bin/env python3
"""Build/refresh pages/prince-of-wales-island-tides.html (Prince of Wales Island ports overview).
Pulls fresh NOAA CO-OPS hi/lo tide predictions for eleven stations around the island, NOAA current predictions
(slack/max) for six passes, NWS coastal zone text for PKZ641/PKZ036/PKZ035, and NDBC realtime obs (stale > 24 h
shown as unavailable). Directory rows come from data/businesses.csv (port_slug craig + prince-of-wales),
de-duplicated. Never invents data. Throttled (1 s between requests, per-run cache)."""
import re, json, time, urllib.request, datetime, html, csv, sys
from pathlib import Path
from zoneinfo import ZoneInfo
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from directory_snippets import (nav_html, footer_html, signup_html, sponsor_html, affiliate_html,
                                ads_placeholder_html, local_news_html, CATEGORY_LABELS, MARINE_ORDER, ASHORE_ORDER)
UA = {"User-Agent": "PacificTides (pacifictides.ak@gmail.com)"}
AK = ZoneInfo("America/Anchorage")
E = html.escape
URL = "https://pacifictides-ak.github.io/pages/prince-of-wales-island-tides.html"

TOWNS = [  # (key, display, NOAA tide station, station label, own page or "")
 ("hydaburg", "Hydaburg", "9450364", "Hydaburg, Sukkwan Strait", "hydaburg-tides.html"),
 ("craig", "Craig", "9450551", "Craig, Klawock Inlet", "craig-tides.html"),
 ("klawock", "Klawock", "9450618", "Shinaku Inlet (about 5 km NW of Klawock)", "klawock-tides.html"),
 ("naukati", "Naukati Bay", "9450817", "Tuxekan, 0.5 mile south of (Tuxekan Passage)", "naukati-bay-tides.html"),
 ("port-protection", "Point Baker &amp; Port Protection", "9451095", "Port Protection (north tip, Sumner Strait)", "point-baker-port-protection-tides.html"),
 ("coffman-cove", "Coffman Cove", "9450906", "Beck Island, Clarence Strait", "coffman-cove-tides.html"),
 ("thorne-bay", "Thorne Bay", "9450625", "Lindeman Cove (about 10 km S of Thorne Bay)", "thorne-bay-tides.html"),
 ("kasaan", "Kasaan", "9450581", "Kasaan, Kasaan Bay", "kasaan-tides.html"),
 ("hollis", "Hollis", "9450544", "Hollis Anchorage, Kasaan Bay", "hollis-tides.html"),
 ("whale-pass", "Whale Pass", "9450938", "Thorne Island, Whale Passage", "whale-pass-tides.html"),
 ("edna-bay", "Edna Bay", "9450859", "Edna Bay, Kosciusko Island", "edna-bay-tides.html"),
]
TOWN = {s: n for s, n, *_ in TOWNS}
CURRENTS = [  # (NOAA current station, label, area)
 ("PCT3256", "Sukkwan Narrows", "Hydaburg"),
 ("SEA0901", "Klawock Narrows, north of Fish Egg Island", "Craig / Klawock"),
 ("PCT3456", "Tuxekan Passage, 0.2 mile S of Tuxekan", "Naukati Bay"),
 ("SEA0604", "Helm Rock (Sumner Strait off Point Baker)", "Point Baker / Port Protection"),
 ("PCT3036", "Lincoln Rock Light, 1 mile west of", "Clarence Strait off Coffman Cove"),
 ("PCT3026", "Narrow Point", "Clarence Strait off Thorne Bay"),
]
ZONES = [
 ("pkz641", "the west coast: Hydaburg, Craig, Klawock, Bucareli Bay, Sea Otter Sound and Naukati approaches"),
 ("pkz036", "the east side: Hollis, Kasaan, Thorne Bay, Coffman Cove and the ferry run to Ketchikan"),
 ("pkz035", "the north end: Point Baker, Port Protection and Sumner Strait"),
]
BUOYS = [
 ("CRGA2", "Craig (CRGA2, NWS/NOS station at Craig)"),
 ("46145", "Central Dixon Entrance buoy (46145, Environment and Climate Change Canada)"),
 ("46205", "West Dixon Entrance buoy (46205, Environment and Climate Change Canada)"),
 ("SPXA2", "Ship Island (SPXA2, Marine Exchange of Alaska, Clarence Strait off Kasaan)"),
 ("CDEA2", "Cape Decision (CDEA2, south tip of Kuiu Island, across Sumner Strait)"),
]
cache = {}
def get(url):
    if url in cache: return cache[url]
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r: cache[url] = r.read().decode("utf-8", "replace")
    time.sleep(1); return cache[url]
now = datetime.datetime.now(AK)
start = (now + datetime.timedelta(days=1)).date() if now.hour >= 18 else now.date()
fetched = now.strftime("%Y-%m-%d %H:%M AKST")
def preds(station, days):
    b = start.strftime("%Y%m%d"); e = (start + datetime.timedelta(days=days)).strftime("%Y%m%d")
    u = (f"https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?product=predictions&application=PacificTides"
         f"&begin_date={b}&end_date={e}&datum=MLLW&station={station}&time_zone=lst_ldt&units=english&interval=hilo&format=json")
    return [(("High" if p["type"] == "H" else "Low"), datetime.datetime.strptime(p["t"], "%Y-%m-%d %H:%M"), float(p["v"]))
            for p in json.loads(get(u))["predictions"]]
def cpreds(station, days=7):
    b = start.strftime("%Y%m%d"); e = (start + datetime.timedelta(days=days)).strftime("%Y%m%d")
    u = (f"https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?product=currents_predictions&application=PacificTides"
         f"&begin_date={b}&end_date={e}&station={station}&time_zone=lst_ldt&units=english&interval=MAX_SLACK&format=json")
    out = []
    for p in json.loads(get(u))["current_predictions"]["cp"]:
        t = datetime.datetime.strptime(p["Time"], "%Y-%m-%d %H:%M"); v = float(p["Velocity_Major"])
        d = int(round(float(p["meanFloodDir"] if p["Type"] == "flood" else p["meanEbbDir"])))
        out.append((p["Type"], t, abs(v), d))
    return out
def tstr(t): return t.strftime("%I:%M %p").lstrip("0")
def hstr(v): return f"{(0.0 if abs(v) < 0.05 else v):.1f}".replace("-", "&minus;") + "&nbsp;ft"
def forecast(zone):
    txt = get(f"https://tgftp.nws.noaa.gov/data/forecasts/marine/coastal/pk/{zone}.txt")
    ex = re.search(r"^Expires:(\d{12})", txt, re.M)
    if ex:
        exp = datetime.datetime.strptime(ex.group(1), "%Y%m%d%H%M").replace(tzinfo=datetime.timezone.utc)
        if exp < datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=2):
            raise RuntimeError(f"stale NWS product {zone}")
    m = re.search(rf"^{zone.upper()}-\d+-\n(.*?)\n\$\$", txt, re.S | re.M)
    blk = m.group(1).strip().split("\n")
    name = blk[0].rstrip("-"); issued = blk[1].strip(); body = "\n".join(blk[2:]).strip()
    heads = re.findall(r"^\.\.\.(.+?)\.\.\.$", body, re.M)
    per = [" ".join(p.split()) for p in re.findall(r"^(\.[A-Z][A-Z ]+\.\.\..*?)(?=^\.[A-Z]|\Z)", body, re.S | re.M)]
    if not per: raise RuntimeError("no periods " + zone)
    return name, issued, heads, per
def obs(st):
    try: txt = get(f"https://www.ndbc.noaa.gov/data/realtime2/{st}.txt")
    except Exception: return None
    rows = [l.split() for l in txt.splitlines() if not l.startswith("#")]
    if not rows: return None
    r = rows[0]
    t = datetime.datetime(int(r[0]), int(r[1]), int(r[2]), int(r[3]), int(r[4]), tzinfo=datetime.timezone.utc).astimezone(AK)
    if datetime.datetime.now(AK) - t > datetime.timedelta(hours=24): return None  # stale -> unavailable
    parts = []
    if r[5] != "MM": parts.append(f"wind {r[5]}°")
    if r[6] != "MM": parts.append(f"{float(r[6])*1.94384:.0f} kt")
    if r[7] != "MM": parts.append(f"gust {float(r[7])*1.94384:.0f} kt")
    if r[8] != "MM": parts.append(f"seas {float(r[8])*3.28084:.1f} ft")
    if r[13] != "MM": parts.append(f"air {float(r[13])*9/5+32:.0f}°F")
    if r[12] != "MM": parts.append(f"{r[12]} hPa")
    if len(r) > 14 and r[14] != "MM": parts.append(f"water {float(r[14])*9/5+32:.0f}°F")
    return (", ".join(parts), t) if parts else None


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc_e}" />
  <link rel="canonical" href="{URL}" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="Pacific Tides" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc_e}" />
  <meta property="og:url" content="{URL}" />
  <meta property="og:image" content="https://pacifictides-ak.github.io/assets/ports/prince-of-wales/thorne-bay-2011-usfs-web.jpg" />
  <meta name="twitter:card" content="summary_large_image" />
  <script type="application/ld+json">
{LD}
  </script>
  <link rel="stylesheet" href="../style.css">
</head>
<body class="port port-pow">
{NAV}
  <main class="wrap">
    <p class="crumb"><a href="../index.html">Directory</a> / Southeast Alaska / Prince of Wales Island</p>
    <div class="pow-mast" role="img" aria-label="Chart-style drawing of Prince of Wales Island with dots for Hydaburg, Craig, Klawock, Naukati Bay, Point Baker, Port Protection, Coffman Cove, Thorne Bay, Kasaan and Hollis"></div>
    <h1>Prince of Wales Island tides &mdash; eleven stations around the island on one page</h1>
    <p class="lede">
      Alaska&rsquo;s third-largest island in one place: this week&rsquo;s high and low tides for <a href="craig-tides.html">Craig</a>, <a href="klawock-tides.html">Klawock</a>, <a href="hydaburg-tides.html">Hydaburg</a>,
      Naukati Bay, Edna Bay, Point Baker &amp; Port Protection, Whale Pass, Coffman Cove, Thorne Bay, Kasaan and Hollis side by side; slack-water times for six narrows and
      passes; the three National Weather Service marine zones that wrap the island (outer coast, Clarence Strait, Sumner Strait); live buoy readings;
      a who-sells-fuel table; and harbor, processor and shore contacts for every town on the road system and the two boat-only villages at the north tip.
      Times are local (AKST/AKDT). Heights are feet above Mean Lower Low Water (MLLW).
    </p>

    <section class="pow-callout" aria-labelledby="pow-callout-heading">
      <h2 id="pow-callout-heading">One island, two tide ranges &mdash; and fuel in only a few places</h2>
      <p><strong>Same clock, very different range.</strong> Against Craig this week, matching highs and lows run {off_line_w} on the outer-coast side,
      and {off_line_e} on the Clarence Strait / Sumner Strait side &mdash; close in time. The size of the tide is what changes: the biggest high-to-low drop at each station in the next five weeks is {range_line}.
      If you trailer from Craig to launch at Thorne Bay or Coffman Cove, expect several more feet of drop than at home and use that side&rsquo;s station for ramps and grids.</p>
      <p><strong>Biggest drop in the next five weeks:</strong> <strong>{BK}</strong> on <strong>{BA_DATE}</strong> &mdash; a <strong>{BA_H}</strong> high at <strong>{BA_T}</strong>,
      then a <strong>{BB_H}</strong> low at <strong>{BB_T}</strong>, about <strong>{BD}&nbsp;ft</strong>. The smallest maximum swing is at {SK} ({SD}&nbsp;ft).{dl_txt}</p>
      <p><strong>Currents:</strong> the strongest predicted current in the next eight days is {STRONG}. All six: {cur_line}.
      Time Sukkwan Narrows, Klawock Narrows and Tuxekan Passage for slack (tables below); Clarence and Sumner straits build steep seas when wind runs against the tide.</p>
      <p><strong>Fuel is the planning constraint.</strong> We could verify marine fuel only at Craig, Thorne Bay, Kasaan (city fuel farm), Hydaburg (City Pier, summer only), Port Protection and Point Baker (seasonal), plus R&amp;R Fuel above the Coffman Cove harbor (call first) &mdash;
      none at Klawock, Hollis or Naukati Bay. See the <a href="#pow-fuel">fuel table</a>. Craig&rsquo;s 52-ft trailer is the only verified haul-out on the island.{warn_txt}</p>
      <p style="color:var(--muted);font-size:0.9rem;">Computed from NOAA CO-OPS tide predictions ({STATIONS}) and current predictions ({cur_names}), {start} onward, plus NWS coastal waters forecast text, fetched {fetched}. Not for navigation.</p>
    </section>

    <section class="port-photo-pair" aria-labelledby="pow-photos-heading">
      <p class="port-photo-pair__label" id="pow-photos-heading">Prince of Wales Island then &amp; now</p>
      <div class="port-photo-grid">
        <figure class="port-photo port-photo--historic">
          <p class="port-photo__era">Historic</p>
          <img
            src="../assets/ports/prince-of-wales/kasaan-cannery-craft-1912-thwaites-web.jpg"
            alt="Black-and-white photo of wooden cannery tenders and fishing boats rafted at the Kasaan cannery dock about 1912, with forest behind"
            loading="lazy" decoding="async" width="766" height="426">
          <figcaption class="port-photo__credit">
            &ldquo;Cannery craft&rdquo; at Kasaan on Kasaan Bay, about 1912 &mdash; tenders like these worked the same Clarence Strait tides as today&rsquo;s Thorne Bay and Coffman Cove boats. Photo by John E. Thwaites, University of Washington Libraries Special Collections.
            <a href="https://commons.wikimedia.org/wiki/File:Fishing_boats_in_harbor,_Kasaan,_ca_1912_(THWAITES_275).jpeg" rel="noopener">Source</a>
            <span class="port-photo__license port-photo__license--pd">Public domain</span>
          </figcaption>
        </figure>
        <figure class="port-photo port-photo--current port-photo--current-primary">
          <p class="port-photo__era">Current</p>
          <img
            src="../assets/ports/prince-of-wales/thorne-bay-2011-usfs-web.jpg"
            alt="Calm water in Thorne Bay reflecting a small spruce-covered islet and forested hills under broken evening cloud"
            loading="lazy" decoding="async" width="1000" height="800">
          <figcaption class="port-photo__credit">
            Thorne Bay on the island&rsquo;s east side, Tongass National Forest. USDA Forest Service Alaska Region,
            <a href="https://commons.wikimedia.org/wiki/File:Thorne_Bay_(8247694669).jpg" rel="noopener">via Wikimedia Commons</a>, resized.
            <span class="port-photo__license port-photo__license--pd">Public domain (U.S. government work)</span>
          </figcaption>
        </figure>
      </div>
    </section>

    <p class="actions">
      <a class="btn" href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9450551" rel="noopener">NOAA Craig</a>
      <a class="btn" href="https://tidesandcurrents.noaa.gov/noaacurrents/predictions?id=PCT3256" rel="noopener">NOAA Sukkwan Narrows</a>
      <a class="btn btn-ghost" href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA chart viewer</a>
      <a class="btn btn-ghost" href="https://www.windy.com/55.75/-132.9" rel="noopener">View on Windy</a>
    </p>

    <aside class="notice">
      <strong>Not for navigation. Not official.</strong> We copy the tide and current predictions below from NOAA CO-OPS for convenience. Always check
      <a href="https://tidesandcurrents.noaa.gov/" rel="noopener">NOAA Tides &amp; Currents</a>
      and current NOAA charts before you work or play on the water. Pacific Tides is not affiliated with or endorsed by NOAA or the National Weather Service.
    </aside>

{SPONSOR}

    <section id="pow-compare" aria-labelledby="pow-compare-heading">
      <h2 id="pow-compare-heading">Port comparison: stations, zones, harbors</h2>
      <p style="color:var(--muted);font-size:0.92rem;">Station IDs from NOAA MDAPI; zone IDs confirmed with the api.weather.gov zone lookup (town points return no zone, so we used water points off each shore); harbor facts from city harbor pages, ADF&amp;G harbor sheets and the Prince of Wales Chamber visitor guide harbormaster list (checked {start}). &ldquo;None verified&rdquo; means we could not confirm it from a public source, not that it does not exist. Processor counts are verified rows located in that town in our directory, not a census.</p>
      <div style="overflow-x:auto;">
      <table class="tides">
<thead><tr><th>Port</th><th>NOAA tide station</th><th>NWS zone</th><th>NDBC obs</th><th>Harbor &amp; harbormaster</th><th>Fuel</th><th>Haul-out / grid</th><th>Seafood processors listed</th><th>Getting there</th></tr></thead>
<tbody>
{COMPARE}
</tbody>
      </table>
      </div>
    </section>

    <section id="pow-fuel" aria-labelledby="pow-fuel-heading">
      <h2 id="pow-fuel-heading">Who sells marine fuel on Prince of Wales Island</h2>
      <p style="color:var(--muted);font-size:0.92rem;">From each city&rsquo;s or operator&rsquo;s public page and the ADF&amp;G harbor sheets, checked {start}. Hours change with the season &mdash; call or hail before you count on fuel, especially at the north end in winter.</p>
      <div style="overflow-x:auto;">
      <table class="tides">
<thead><tr><th>Town</th><th>Fuel</th><th>Hours / how to get it</th><th>Source</th></tr></thead>
<tbody>
{FUEL}
</tbody>
      </table>
      </div>
    </section>

{DAYS}
    <p style="color:var(--muted);font-size:0.9rem;">Tide data: NOAA CO-OPS stations {STATIONS} (Tuxekan and Port Protection are subordinate to Sitka; the others are NOAA harmonic stations), predictions (hi/lo, MLLW, local standard/daylight time). Klawock and Thorne Bay use the nearest NOAA station (Shinaku Inlet, Lindeman Cove). H = high, L = low. Refreshed with each nightly build; snapshot fetched {fetched}.</p>

{CURS}

    <section id="marine-weather">
      <h2>Marine weather &amp; cameras</h2>
      <aside class="notice">
        <strong>Not for navigation.</strong> NWS/NDBC data is for information only. Always check official marine forecasts, warnings, and notices before you go.
        Pacific Tides is not affiliated with or endorsed by NOAA or the National Weather Service. Each zone below shows the first four forecast periods; open the official zone forecast for the full text.
        NDBC stations with no report in the last 24 hours are shown as unavailable.
      </aside>
{WX}
      <h3>Harbor webcams</h3>
      <ul class="news-list">
{CAMS}
      </ul>
      <p style="color:var(--muted);font-size:0.9rem;">Not listed: the FAA Kasaan (site 187) and Coffman Cove (site 247) camera sites, whose last images are from October 2026. All six links were checked {start}; we link only and never rehost images.</p>
      <p class="actions">
        <a class="btn btn-ghost" href="https://www.windy.com/55.75/-132.9" rel="noopener">View on Windy</a>
        <a class="btn btn-ghost" href="https://www.weather.gov/ajk/" rel="noopener">NWS Juneau</a>
        <a class="btn btn-ghost" href="https://www.ndbc.noaa.gov/" rel="noopener">NOAA NDBC</a>
        <a class="btn btn-ghost" href="https://marine.weather.gov/" rel="noopener">NWS Marine Weather</a>
      </p>
    </section>

    <section id="pow-notes" aria-labelledby="pow-notes-heading">
      <h2 id="pow-notes-heading">Island-wide boater notes (official links)</h2>
      <ul class="news-list">
        <li><a href="https://interislandferry.com/" rel="noopener">Inter-Island Ferry Authority</a>: the Hollis&ndash;Ketchikan car ferry across Clarence Strait (Hollis terminal is in Clark Bay; check the schedule and weather holds).</li>
        <li><a href="https://www.adfg.alaska.gov/index.cfm?adfg=ByAreaSoutheastPrinceofWales.main" rel="noopener">ADF&amp;G Prince of Wales Management Area</a> for sport-fishing regulations and emergency orders, and <a href="https://www.adfg.alaska.gov/index.cfm?adfg=CommercialByAreaSoutheast.main" rel="noopener">ADF&amp;G Southeast commercial fisheries</a> for openers.</li>
        <li>ADF&amp;G harbor sheets: <a href="https://www.adfg.alaska.gov/static-sf/Region1/FishingStoryMap/Print/Harbors/Point%20Baker.pdf" rel="noopener">Point Baker</a> and <a href="https://www.adfg.alaska.gov/static-sf/Region1/FishingStoryMap/Print/Harbors/Port%20Protection.pdf" rel="noopener">Port Protection</a> (the Labouchere Bay gravel ramp is about a mile from Port Protection and 108 road miles from Craig).</li>
        <li><a href="https://www.thornebay-ak.gov/1215/Harbor-Department" rel="noopener">Thorne Bay Harbor Department</a> (two harbors, fuel dock, grid, launch) and <a href="https://www.ccalaska.com/harbor" rel="noopener">Coffman Cove harbor</a> (moorage agreements and rates).</li>
        <li><a href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA ENC chart viewer</a> for Bucareli Bay, Sea Otter Sound, Clarence Strait and Sumner Strait. We link to NOAA&rsquo;s viewer and do not host charts.</li>
      </ul>
    </section>

    <section class="directory" id="local-directory">
      <h2>Prince of Wales Island marine &amp; shore directory</h2>
      <p style="color:var(--muted);font-size:0.92rem;">Harbors, fuel, haul-out, marine services, seafood processors, shore needs and travel links in {TOWNS_LISTED} &mdash; {dir_count} verified public listings ({n_proc} seafood processors), each with a public source in our data file. <a href="../advertise.html#list-free">List free</a> · <a href="../advertise.html#local">Get featured ($10/mo or $100/yr)</a></p>
      <h3 class="dir-cat">Marine services</h3>
{DIR}
    </section>
    <p style="color:var(--muted);font-size:0.92rem;">Listings are a courtesy, not an endorsement. Basic listings are free; a <a href="../advertise.html#local">Featured listing is $10/month or $100/year</a>; island-wide <a href="../advertise.html#port-sponsor">Port Sponsor</a> spots are open. For corrections or a free listing, contact J.L. Miller at <a href="mailto:pacifictides.ak@gmail.com">pacifictides.ak@gmail.com</a> (email only).</p>

{NEWS}
{SIGNUP}
{AFF}
{ADS}

    <section class="other-alaska-ports" aria-labelledby="other-ports-heading">
      <h2 id="other-ports-heading">Nearby port pages</h2>
      <ul>
        <li><a href="craig-tides.html">Craig tides</a> (full port page with grids, haul-out and 70+ listings)</li>
        <li><a href="point-baker-port-protection-tides.html">Point Baker &amp; Port Protection tides</a></li>
        <li><a href="thorne-bay-tides.html">Thorne Bay tides</a></li>
        <li><a href="hydaburg-tides.html">Hydaburg tides</a></li>
        <li><a href="coffman-cove-tides.html">Coffman Cove tides</a></li>
        <li><a href="klawock-tides.html">Klawock tides</a></li>
        <li><a href="hollis-tides.html">Hollis tides</a></li>
        <li><a href="naukati-bay-tides.html">Naukati Bay tides</a></li>
        <li><a href="kasaan-tides.html">Kasaan tides</a></li>
        <li><a href="whale-pass-tides.html">Whale Pass tides</a></li>
        <li><a href="edna-bay-tides.html">Edna Bay tides</a></li>
        <li><a href="auke-bay-tides.html">Auke Bay tides</a></li>
        <li><a href="ketchikan-tides.html">Ketchikan tides</a> (across Clarence Strait by the Hollis ferry)</li>
        <li><a href="metlakatla-tides.html">Metlakatla tides</a> (Annette Island, south of Ketchikan)</li>
        <li><a href="wrangell-tides.html">Wrangell tides</a></li>
        <li><a href="petersburg-tides.html">Petersburg tides</a></li>
        <li><a href="kupreanof-tides.html">Kupreanof tides</a></li>
        <li><a href="kake-tides.html">Kake tides</a></li>
        <li><a href="port-alexander-tides.html">Port Alexander tides</a></li>
        <li><a href="sitka-tides.html">Sitka tides</a></li>
        <li><a href="icy-strait-chatham-tides.html">Icy Strait &amp; Chatham Strait overview</a></li>
        <li><a href="prince-william-sound-tides.html">Prince William Sound overview</a></li>
      </ul>
      <p><a href="../index.html">All Pacific Tides ports</a>
       · <a href="alaska-harbor-fuel-haulout.html">Harbor, fuel &amp; haul-out directory</a></p>
    </section>

    <section class="sources">
      <h2>Sources</h2>
      <ul>
        <li>NOAA CO-OPS tide stations (MDAPI): {SRC_TIDES}</li>
        <li>NOAA CO-OPS current stations: {SRC_CURS} (product=currents_predictions, interval=MAX_SLACK, default near-surface bin); SEA0606 Port Protection returns &ldquo;weak and variable&rdquo;</li>
        <li>Predictions API: <code>api.tidesandcurrents.noaa.gov/api/prod/datagetter</code> (product=predictions, interval=hilo, datum=MLLW, time_zone=lst_ldt)</li>
        <li>NWS Juneau coastal waters forecast zones PKZ641, PKZ036, PKZ035 (text from tgftp.nws.noaa.gov); zones confirmed via the api.weather.gov zone lookup at water points off Hydaburg, Thorne Bay and Point Baker</li>
        <li>NDBC observations: {BUOYLIST}; 46145 and 46205: Data Source: Environment and Climate Change Canada</li>
        <li>Harbor and fuel facts: City of Craig, City of Thorne Bay and City of Coffman Cove harbor pages; Alaska Municipal League 2026 Hydaburg profile; ADF&amp;G Point Baker and Port Protection harbor sheets; Prince of Wales Chamber of Commerce 2023 visitor guide (harbormaster list) and member directory</li>
        <li>Webcams: FAA WeatherCams site API (camera freshness checked {start})</li>
        <li>Directory: <code>data/businesses.csv</code> rows for port_slug craig and prince-of-wales (duplicates removed), each with its public source URL</li>
        <li>Photos: John E. Thwaites / University of Washington Libraries (public domain); USDA Forest Service Alaska Region (public domain). Graphics: original Pacific Tides artwork.</li>
      </ul>
    </section>
  </main>
{FOOT}
</body>
</html>
"""

# ---------- data ----------
week = {s: preds(sid, 7) for s, _, sid, _, _ in TOWNS}
long = {s: preds(sid, 35) for s, _, sid, _, _ in TOWNS}
cur = {c: cpreds(c) for c, _, _ in CURRENTS}
def biggest(ev):
    best = None
    for a, b in zip(ev, ev[1:]):
        if a[0] == "High" and b[0] == "Low":
            d = a[2] - b[2]
            if not best or d > best[0]: best = (d, a, b)
    return best
big = {s: biggest(v) for s, v in long.items()}
bk = max(big, key=lambda k: big[k][0]); bd, ba, bb = big[bk]
sk = min(big, key=lambda k: big[k][0]); sd = big[sk][0]
def offsets(k, ref="craig"):
    out = []
    for kind, t, v in week[ref]:
        c = min(week[k], key=lambda x: abs((x[1] - t).total_seconds()))
        if c[0] == kind and abs((c[1] - t).total_seconds()) < 3 * 3600: out.append((c[1] - t).total_seconds() / 60)
    return out
offs = {k: offsets(k) for k, *_ in TOWNS if k != "craig"}
off_rng = {k: (int(round(min(v))), int(round(max(v)))) for k, v in offs.items() if v}
cmax = {c: max((x for x in cur[c] if x[0] in ("flood", "ebb")), key=lambda x: x[2]) for c, _, _ in CURRENTS}
fc = {z: forecast(z) for z, _ in ZONES}
ob = {b: obs(b) for b, _ in BUOYS}
warn = [(z, fc[z][0], fc[z][2]) for z, _ in ZONES if fc[z][2]]
# lowest daylight (8 AM-4 PM) low at Craig in 35 days -> grid planning
day_lows = [(t, v) for k, t, v in long["craig"] if k == "Low" and 8 <= t.hour < 16]
dl = min(day_lows, key=lambda x: x[1]) if day_lows else None

# ---------- directory (craig + prince-of-wales rows; town derived from name/address) ----------
TOWN_RE = [("port-protection", r"Port Protection|Wooden Wheel"), ("point-baker", r"Point Baker"),
           ("thorne-bay", r"Thorne Bay"), ("coffman-cove", r"Coffman Cove"), ("whale-pass", r"Whale Pass"), ("edna-bay", r"Edna Bay"), ("hydaburg", r"Hydaburg"),
           ("kasaan", r"Kasaan"), ("naukati", r"Naukati"), ("hollis", r"Hollis"), ("klawock", r"Klawock"),
           ("ketchikan", r"Ketchikan")]
TOWN_LABEL = dict(TOWN, **{"point-baker": "Point Baker", "port-protection": "Port Protection", "ketchikan": "Ketchikan (serves POW)", "craig": "Craig"})
OVERRIDE = {"Snow Pass Seafoods": "coffman-cove", "Taquan Air (Craig/Klawock service)": "ketchikan",
            "Inter-Island Ferry Authority (Hollis–Ketchikan)": "hollis", "The Chop Shop — custom fish processing": "klawock"}
def town_of(r):
    if r["name"] in OVERRIDE: return OVERRIDE[r["name"]]
    for k, pat in TOWN_RE:
        if re.search(pat, r["name"]): return k
    for k, pat in TOWN_RE:
        if re.search(pat, r["address"]): return k
    return "craig"
TORDER = {k: i for i, k in enumerate(["craig", "klawock", "hydaburg", "hollis", "kasaan", "thorne-bay", "coffman-cove", "whale-pass", "naukati", "edna-bay", "point-baker", "port-protection", "ketchikan"])}
DIR_CATS = MARINE_ORDER + ASHORE_ORDER
seen, rows = set(), []
for r in csv.DictReader(open(ROOT / "data" / "businesses.csv")):
    if r["port_slug"] not in ("craig", "prince-of-wales") or r["category"] not in DIR_CATS: continue
    key = (r["category"], re.sub(r"\W+", "", r["name"].lower()))
    if key in seen: continue
    seen.add(key); r = dict(r); r["town"] = town_of(r); rows.append(r)
def listing(it):
    meta = [f'<strong>{TOWN_LABEL[it["town"]]}</strong>']
    if it.get("phone"): meta.append(f'<a href="tel:{E(it["phone"].replace("-", ""))}">{E(it["phone"])}</a>')
    if it.get("email"): meta.append(f'<a href="mailto:{E(it["email"])}">{E(it["email"])}</a>')
    if it.get("website"): meta.append(f'<a href="{E(it["website"])}" rel="noopener">Website</a>')
    if it.get("address"): meta.append(E(it["address"]))
    cls = "listing featured" if it.get("featured") == "yes" else "listing"
    desc = f'<div class="desc">{E(it["description"])}</div>' if it.get("featured") == "yes" and it.get("description") else ""
    return f'      <div class="{cls}"><div class="name">{E(it["name"])}</div><div class="meta">{" · ".join(meta)}</div>{desc}</div>'
dir_out, dir_count = [], 0
for cat in DIR_CATS:
    if cat == ASHORE_ORDER[0]: dir_out.append('      <h3 class="dir-cat">Ashore for boaters</h3>')
    items = sorted([r for r in rows if r["category"] == cat], key=lambda x: (0 if x.get("featured") == "yes" else 1, TORDER[x["town"]], x["name"].lower()))
    label = "Getting there: ferry, floatplane &amp; air" if cat == "airport_floatplane" else E(CATEGORY_LABELS[cat])
    dir_out.append(f'      <h4 class="dir-cat" style="font-size:0.95rem;margin-top:0.7rem;">{label}</h4>')
    if not items:
        dir_out.append('      <p class="dir-empty">No verified listing yet on the island — <a href="../advertise.html#list-free">list your business free</a>.</p>'); continue
    for it in items: dir_out.append(listing(it)); dir_count += 1
n_proc = sum(1 for r in rows if r["category"] == "seafood_processors")
towns_listed = sorted({r["town"] for r in rows if r["town"] != "ketchikan"}, key=lambda k: TORDER[k])

# ---------- html pieces ----------
def tname(s, name, page):
    return f'<a href="{page}">{name}</a>' if page else name
def day_tables():
    out = ['<section class="tide-tables">']
    days = sorted({t.date() for k in week for (_, t, _) in week[k]})[:8]
    for d in days:
        out.append(f"<h2>{d.strftime('%A, %B')} {d.day}, {d.year}</h2>")
        out.append('<div style="overflow-x:auto;"><table class="tides">\n<thead><tr><th>Station</th><th>Tides (local time, height above MLLW)</th></tr></thead>\n<tbody>')
        for s, name, sid, label, page in TOWNS:
            ev = [f"{'H' if kind == 'High' else 'L'} {tstr(t)} {hstr(v)}" for kind, t, v in week[s] if t.date() == d]
            out.append(f"<tr><td>{tname(s, name, page)}<br><span style=\"color:var(--muted);font-size:0.85rem;\">NOAA {sid} {E(label)}</span></td><td>{' · '.join(ev)}</td></tr>")
        out.append("</tbody>\n</table></div>")
    out.append("    </section>")
    return "\n".join(out)
def current_tables():
    out = ['<section class="current-tables" id="currents">',
           '<h2>Tidal currents in the narrows &mdash; slack water and maximum flood/ebb</h2>',
           f'<p style="color:var(--muted);font-size:0.92rem;">NOAA CO-OPS current predictions (default near-surface bin) for {", ".join(f"<a href=\"https://tidesandcurrents.noaa.gov/noaacurrents/predictions?id={c}\" rel=\"noopener\">{c}</a> {E(l)}" for c, l, _ in CURRENTS)}. S = slack, F = max flood, E = max ebb (speed in knots, set in degrees true). Times local (AKST/AKDT). Predictions, not observations; wind, swell and runoff change real currents. NOAA lists the Port Protection station (SEA0606) itself as &ldquo;weak and variable,&rdquo; so the Sumner Strait table uses Helm Rock just outside. Not for navigation. Fetched {fetched}.</p>']
    days = sorted({t.date() for c in cur for (_, t, _, _) in cur[c]})[:8]
    for d in days:
        out.append(f"<h3>{d.strftime('%A, %B')} {d.day}, {d.year}</h3>")
        out.append('<div style="overflow-x:auto;"><table class="tides currents">\n<thead><tr><th>Current station</th><th>Slack &amp; max current (local time)</th></tr></thead>\n<tbody>')
        for c, label, area in CURRENTS:
            ev = []
            for kind, t, v, dr in cur[c]:
                if t.date() != d: continue
                ev.append(f"S {tstr(t)}" if kind == "slack" else f"{'F' if kind == 'flood' else 'E'} {tstr(t)} {v:.1f}&nbsp;kt&nbsp;{dr}°")
            out.append(f"<tr><td>{E(label)}<br><span style=\"color:var(--muted);font-size:0.85rem;\">NOAA {c} · {E(area)}</span></td><td>{' · '.join(ev)}</td></tr>")
        out.append("</tbody>\n</table></div>")
    out.append("    </section>")
    return "\n".join(out)
def weather():
    out = []
    for z, area in ZONES:
        name, issued, heads, per = fc[z]; Z = z.upper()
        out += [f'      <h3>NWS marine forecast — {E(name)} ({Z})</h3>',
                f'      <p style="color:var(--muted);font-size:0.92rem;">For {area}. Issued {E(issued)}. Snapshot fetched {fetched} from NWS text product. <a href="https://marine.weather.gov/MapClick.php?zoneid={Z}&amp;TextType=1" rel="noopener">Official zone forecast</a> · <a href="https://tgftp.nws.noaa.gov/data/forecasts/marine/coastal/pk/{z}.txt" rel="noopener">Raw text</a></p>']
        for h in heads: out.append(f"<p><strong>...{E(h)}...</strong></p>")
        out.append('      <ul class="forecast-periods">')
        for p in per[:4]: out.append(f"        <li>{E(p)}</li>")
        out.append("      </ul>")
    for b, label in BUOYS:
        out.append(f"      <h3>Nearby NDBC observation — {label}</h3>")
        o = ob[b]
        eccc = " Data Source: Environment and Climate Change Canada (distributed via NOAA NDBC)." if b in ("46145", "46205") else ""
        if o:
            out.append(f"      <p><strong>{o[0]}</strong></p>")
            out.append(f'      <p style="color:var(--muted);font-size:0.92rem;">Observation time {o[1].strftime("%Y-%m-%d %H:%M")} AKST (converted to AKST). Attribution: NOAA NDBC station <a href="https://www.ndbc.noaa.gov/station_page.php?station={b}" rel="noopener">{b}</a>.{eccc} Snapshot fetched {fetched}.</p>')
        else:
            out.append(f'      <p style="color:var(--muted);font-size:0.92rem;">Unavailable: no report in the 24 hours before fetch {fetched}, or realtime file unavailable. Check NOAA NDBC <a href="https://www.ndbc.noaa.gov/station_page.php?station={b}" rel="noopener">{b}</a>.{eccc}</p>')
    return "\n".join(out)

if warn:
    groups = {}
    for z, n, h in warn: groups.setdefault(" / ".join(h).title(), []).append(z.upper())
    calm = [z.upper() for z, _ in ZONES if not fc[z][2]]
    w = "; ".join(f"<strong>{E(h)}</strong> for {', '.join(zs)}" for h, zs in groups.items())
    warn_txt = f" In the forecasts fetched {fetched}: {w}" + (f"; no headline for {', '.join(calm)}." if calm else ".")
else:
    warn_txt = f" No advisory headline in any of the three zones at fetch ({fetched})."
def ckt(c):
    k, t, v, d = cmax[c]
    return f"<strong>{v:.1f}&nbsp;kt</strong> ({'flood' if k == 'flood' else 'ebb'}, {t.strftime('%a %b')} {t.day} {tstr(t)})"
def offtxt(k):
    a, b = off_rng[k]
    if a >= 0 and b >= 0: return f"{a}&ndash;{b} min later" if a != b else f"{a} min later"
    if a <= 0 and b <= 0:
        a, b = -b, -a
        return (f"up to {b} min earlier" if a == 0 else f"{a}&ndash;{b} min earlier") if a != b else f"{a} min earlier"
    return f"{-a} min earlier to {b} min later"
strongest = max(CURRENTS, key=lambda c: cmax[c[0]][2])
cur_line = " · ".join(f"{E(l)} {ckt(c)}" for c, l, _ in CURRENTS)
west = [k for k in ("hydaburg", "klawock", "naukati", "edna-bay") if k in off_rng]
east = [k for k in ("hollis", "kasaan", "thorne-bay", "coffman-cove", "whale-pass", "port-protection") if k in off_rng]
off_line_w = "; ".join(f"{TOWN[k]} {offtxt(k)}" for k in west)
off_line_e = "; ".join(f"{TOWN[k]} {offtxt(k)}" for k in east)
RORDER = ["hydaburg", "craig", "klawock", "naukati", "edna-bay", "port-protection", "whale-pass", "coffman-cove", "thorne-bay", "kasaan", "hollis"]
range_line = ", ".join(f"{TOWN[k]} <strong>{big[k][0]:.1f}&nbsp;ft</strong>" for k in sorted(RORDER, key=lambda k: -big[k][0]))
cur_names = ", ".join(f"{c} {l}" for c, l, _ in CURRENTS)
dl_txt = (f" The lowest daylight low at Craig in the next five weeks is <strong>{hstr(dl[1])}</strong> at <strong>{tstr(dl[0])}</strong> on <strong>{dl[0].strftime('%A, %B')} {dl[0].day}</strong> &mdash; the grid tide to plan around." if dl else "")

title = "Prince of Wales Island Tides — Craig, Klawock, Hydaburg, Thorne Bay, Coffman Cove, Point Baker | Pacific Tides"
desc = ("Free tide tables for eleven Prince of Wales Island stations side by side (NOAA): Hydaburg, Craig, Klawock, Naukati, Edna Bay, Point Baker/Port Protection, "
        "Whale Pass, Coffman Cove, Thorne Bay, Kasaan and Hollis, plus slack and max currents for six narrows, NWS PKZ641/PKZ036/PKZ035, buoy obs, a fuel-dock table and harbor, processor and shore contacts.")
ld = {"@context": "https://schema.org", "@graph": [
  {"@type": "WebPage", "@id": URL + "#webpage", "url": URL, "name": html.unescape(title), "description": desc,
   "isPartOf": {"@id": "https://pacifictides-ak.github.io/#website"}, "about": {"@id": URL + "#dataset"}},
  {"@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://pacifictides-ak.github.io/"},
    {"@type": "ListItem", "position": 2, "name": "Prince of Wales Island tides & ports", "item": URL}]},
  {"@type": "Dataset", "@id": URL + "#dataset", "name": "Prince of Wales Island tide and current predictions (NOAA " + ", ".join(sid for _, _, sid, _, _ in TOWNS) + "; " + ", ".join(c for c, _, _ in CURRENTS) + ")",
   "description": "High/low tide and slack/max current predictions for NOAA CO-OPS stations around Prince of Wales Island, Southeast Alaska. Informational only; not for navigation.",
   "creator": {"@type": "Organization", "name": "NOAA Center for Operational Oceanographic Products and Services (CO-OPS)"},
   "license": "https://www.commerce.gov/page/license-noaa-data", "url": URL,
   "isBasedOn": "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter",
   "spatialCoverage": {"@type": "Place", "name": "Prince of Wales Island, Alaska", "geo": {"@type": "GeoCoordinates", "latitude": 55.75, "longitude": -132.9}}}]}

def st(sid): return f'NOAA <a href="https://tidesandcurrents.noaa.gov/stationhome.html?id={sid}" rel="noopener">{sid}</a>'
def row(cells): return "<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>"
def pc(*keys): return str(sum(1 for r in rows if r["category"] == "seafood_processors" and r["town"] in keys))
compare = "\n".join([
 row(['<a href="craig-tides.html"><strong>Craig</strong></a>', st("9450551") + " Klawock Inlet", "PKZ641", "CRGA2 · 46145",
      'City of Craig harbormaster <a href="tel:9078263404">907-826-3404</a>, VHF 16; North Cove, South Cove, City Float, False Island ramp; transient first come, first served',
      'Petro Marine (Petro 49) <a href="tel:9078263296">907-826-3296</a>', "City Brownell trailer (about 52&nbsp;ft / 50 tons) + tidal grids", pc("craig"), "Road; Craig seaplane base; Klawock airport 7 mi"]),
 row(['<a href="klawock-tides.html"><strong>Klawock</strong></a>', st("9450618") + " Shinaku Inlet + current SEA0901", "PKZ641", "CRGA2 · 46145",
      'City of Klawock harbor master <a href="tel:9077552261">907-755-2261</a>; 792&nbsp;ft city floats + KCA floats; harbor can ice up in hard freezes', "No marine fuel dock (Coast Pilot: nearest is Craig)", "68-ft tidal grid (Coast Pilot)", pc("klawock"), "Road; Klawock Airport (AKW, 5,000-ft paved)"]),
 row(['<a href="hydaburg-tides.html"><strong>Hydaburg</strong></a>', st("9450364") + " Sukkwan Strait + current PCT3256", "PKZ641", "CRGA2 · 46205",
      'City of Hydaburg <a href="tel:9072853761">907-285-3761</a>; state floats (about 160 berths) + City Pier, breakwater float', "Summer only at the City Pier (Coast Pilot)", "100 &times; 39-ft tidal grid (use Craig for haul-out)", pc("hydaburg"), "Road (Hydaburg Hwy); floatplane"]),
 row(['<a href="hollis-tides.html"><strong>Hollis</strong></a>', st("9450544") + " Hollis Anchorage, Kasaan Bay + current SEA0709", "PKZ036", "SPXA2 · GIXA2",
      'Small public float with seaplane float + surfaced launch ramp (Coast Pilot 8 ch. 5); Inter-Island Ferry terminal in Clark Bay (community council <a href="tel:9075307500">907-530-7500</a>)', "No marine fuel dock verified", "None verified (use Craig trailer)", pc("hollis"), "IFA ferry to Ketchikan; road; Clark Bay Seaplane Base (HYL)"]),
 row(['<a href="kasaan-tides.html"><strong>Kasaan</strong></a>', st("9450581") + " Kasaan, Kasaan Bay + current SEA0709", "PKZ036", "SPXA2 · GIXA2",
      'City of Kasaan <a href="tel:9075422212">907-542-2212</a>; city float + floating breakwater; seaplane float (boats may tie, FAA)', 'City fuel farm: 24/7, card only (city page, updated 11/12/26); older guide said limited/by schedule &mdash; call <a href="tel:9075422212">907-542-2212</a>', "None verified", pc("kasaan"), "17-mi gravel road; Kasaan Seaplane Base (KXA)"]),
 row(['<a href="thorne-bay-tides.html"><strong>Thorne Bay</strong></a>', st("9450625") + " Lindeman Cove", "PKZ036", "SPXA2",
      'Harbormaster <a href="tel:9072040815">907-204-0815</a> (City Hall 907-828-3380), VHF 16; Main Harbor + Davidson Landing', "City fuel dock, diesel &amp; gas, regular hours", "Tidal grid; boat launch", pc("thorne-bay"), "Road; floatplane"]),
 row(['<a href="coffman-cove-tides.html"><strong>Coffman Cove</strong></a>', st("9450906") + " Beck Island + current PCT3036", "PKZ036", "SPXA2 · CDEA2",
      'City harbor <a href="tel:9073292233">907-329-2233</a>, VHF 16; 60 slips + 180&nbsp;ft transient, drive-down ramp', 'R&amp;R Fuel &amp; Service above the harbor (gas, diesel, propane; hours unpublished) <a href="tel:9073292254">907-329-2254</a>', "None verified", pc("coffman-cove"), "Road; floatplane"]),
 row(['<a href="whale-pass-tides.html"><strong>Whale Pass</strong></a>', st("9450938") + " Thorne Island, Whale Passage + current PCT3161 Kashevarof Passage", "PKZ036", "WGXA2 · CDEA2",
      'City of Whale Pass harbormaster <a href="tel:9078465233">907-846-5233</a>; basic city float, slips &amp; launch ramp (no power, water or fuel); seaplane base 96Z; chamber: moorage is private', 'No fuel dock; Last Chance Gas Station (land-based, limited hours; chamber: no diesel). Diesel: Coffman Cove or Wrangell', "None verified", pc("whale-pass"), "Road (end of the road, 27 mi past Naukati); Taquan floatplane"]),
 row(['<a href="edna-bay-tides.html"><strong>Edna Bay</strong></a>', st("9450859") + " Edna Bay (Kosciusko Island) + current SEA0622 Warren Channel", "PKZ641 · PKZ035", "CDEA2 · CRGA2",
      'City of Edna Bay (DOT&amp;PF agent) acting harbormaster <a href="tel:9075946300">907-594-6300</a>; state transient float &amp; floatplane float; no road to POW', 'City Bulk Fuel Facility: gas, #2 diesel, heating oil, Fridays 4&ndash;6 PM (land-based; call 907-594-6300)', "None verified", pc("edna-bay"), "Boat or Taquan floatplane only (Tue/Thu); ~17 NM by water to Naukati"]),
 row(['<a href="naukati-bay-tides.html"><strong>Naukati Bay</strong></a>', st("9450817") + " Tuxekan + current PCT3456", "PKZ641 · PKZ035", "CRGA2 · CDEA2",
      'Public dock: launch ramp, floatplane dock, finger slips, ~250&nbsp;ft commercial moorage (Naukati Bay, Inc.; harbor <a href="tel:9076294319">907-629-4319</a>)', 'No fuel float verified; Naukati Connection store sells gas, diesel &amp; propane <a href="tel:9076294104">907-629-4104</a>', "None verified (use Craig trailer)", pc("naukati"), "Road; Naukati Bay Seaplane Base (AK62)"]),
 row(['<a href="point-baker-port-protection-tides.html"><strong>Point Baker &amp; Port Protection</strong></a>', st("9451095") + " + current SEA0604 Helm Rock", "PKZ035", "CDEA2",
      'State floats: Point Baker (440&nbsp;ft; community association <a href="tel:9075592204">907-559-2204</a>), Port Protection (transient along main dock)', 'Wooden Wheel Cove Trading Post <a href="tel:9074892222">907-489-2222</a> (gas &amp; diesel, seasonal); Point Baker float fuel (seasonal)', "None verified", pc("point-baker", "port-protection"), "Boat or floatplane only; Labouchere Bay gravel ramp (108 road miles from Craig)"]),
])
fuel = "\n".join([
 row(['<a href="craig-tides.html">Craig</a>', "Petro Marine Services (Petro 49) fuel dock", "Winter Mon&ndash;Sat 8 AM&ndash;5 PM; summer (May&ndash;Sep) Mon&ndash;Sat 7&ndash;6, Sun 8&ndash;6 (checked 2026-11-21)", '<a href="https://www.craigak.com/harbor/page/craig-fuel-dock" rel="noopener">City of Craig</a>']),
 row(["Thorne Bay", "City harbor fuel dock (diesel &amp; gas)", "&ldquo;The fuel dock has regular hours&rdquo; &mdash; harbormaster 907-204-0815, VHF 16", '<a href="https://www.thornebay-ak.gov/1215/Harbor-Department" rel="noopener">City of Thorne Bay</a>']),
 row(['<a href="kasaan-tides.html">Kasaan</a>', "City of Kasaan fuel farm (diesel, gas, propane, heating fuel)", "City services page (updated 11/12/26): open 24 hours, 7 days, card only; older chamber guide said limited/scheduled &mdash; call 907-542-2212 to confirm (checked 2026-12-10)", '<a href="https://www.cityofkasaan.org/city-services" rel="noopener">City of Kasaan city services</a>']),
 row(["Port Protection", "Wooden Wheel Cove Trading Post", "Gas &amp; diesel on the float; seasonal &mdash; call 907-489-2222", '<a href="https://www.adfg.alaska.gov/static-sf/Region1/FishingStoryMap/Print/Harbors/Port%20Protection.pdf" rel="noopener">ADF&amp;G harbor sheet</a>']),
 row(["Point Baker", "Fuel sales on the state float", "Seasonal; Point Baker Community Association 907-559-2204", '<a href="https://www.adfg.alaska.gov/static-sf/Region1/FishingStoryMap/Print/Harbors/Point%20Baker.pdf" rel="noopener">ADF&amp;G harbor sheet</a>']),
 row(['<a href="hydaburg-tides.html">Hydaburg</a>', "City of Hydaburg Pier", "Gasoline &amp; diesel during the summer only; confirm with City Hall 907-285-3761", '<a href="https://nauticalcharts.noaa.gov/publications/coast-pilot/files/cp8/CPB8_C06_WEB.pdf" rel="noopener">NOAA Coast Pilot 8 ch. 6</a>']),
 row(['<a href="coffman-cove-tides.html">Coffman Cove</a>', "R&amp;R Fuel &amp; Service, above the harbor (gas, diesel, propane, ice)", "Hours not published &mdash; call 907-329-2254 before counting on it (checked 2026-12-06)", '<a href="https://www.ccalaska.com/business/rr-fuel-service" rel="noopener">City of Coffman Cove directory</a>']),
 row(['<a href="klawock-tides.html">Klawock</a>', "No fuel dock; Black Bear Store sells road gas 24/7 (jerry cans)", "Coast Pilot 8 ch. 6: nearest fuel facility is Craig, about 6 NM by water (checked 2026-12-07)", '<a href="https://nauticalcharts.noaa.gov/publications/coast-pilot/files/cp8/CPB8_C06_WEB.pdf" rel="noopener">NOAA Coast Pilot 8 ch. 6</a>']),
 row(['<a href="hollis-tides.html">Hollis</a>', "No marine fuel dock verified", "Plan to fuel by road in Craig (Petro 49) or at The Port at Thorne Bay (checked 2026-12-08)", '<a href="https://nauticalcharts.noaa.gov/publications/coast-pilot/files/cp8/CPB8_C05_WEB.pdf" rel="noopener">NOAA Coast Pilot 8 ch. 5</a>']),
 row(['<a href="whale-pass-tides.html">Whale Pass</a>', "No fuel dock; Last Chance Gas Station (land-based)", "Limited hours; chamber community page says no diesel (its 2025 printed guide says gas and diesel); city harbor has no fuel &mdash; call the city 907-846-5222 (checked 2026-12-11)", '<a href="https://cityofwhalepass.com/departments-%26-services-1" rel="noopener">City of Whale Pass</a>']),
 row(['<a href="edna-bay-tides.html">Edna Bay</a>', "City of Edna Bay Bulk Fuel Facility (land-based)", "Gasoline, #2 ULSD diesel &amp; heating oil year-round; open Fridays 4&ndash;6 PM, after-hours $50 when available; bulkfuel@cityofednabay.org / 907-594-6300 (checked 2026-12-12)", '<a href="https://www.cityofednabay.org/bulkfuel" rel="noopener">City of Edna Bay</a>']),
 row(['<a href="naukati-bay-tides.html">Naukati Bay</a>', "No marine fuel float verified; Naukati Connection store sells gas, diesel &amp; propane", "Weekdays; call 907-629-4104 before counting on it. Nearest marine fuel dock: Petro 49, Craig (checked 2026-12-09)", '<a href="https://discoverpowisland.com/wp-content/uploads/guide-2025-web-3.pdf" rel="noopener">POW Chamber 2025 guide</a>']),
])
cams = [(159, "Craig", "Craig waterfront and Bucareli Bay approaches"), (25, "Klawock", "four views from Klawock Airport over Klawock Inlet"),
        (104, "Hydaburg", "Sukkwan Strait and the town"), (1110, "Thorne Bay", "four-camera visual weather station over the bay"),
        (1113, "Whale Pass", "seaplane base on Whale Passage, north-east Prince of Wales; see the Whale Pass tides page"), (226, "Edna Bay", "seaplane float at Edna Bay, Kosciusko Island, across Sea Otter Sound (east camera out of order); see the Edna Bay tides page")]
# FAA sites whose images have gone stale: keep the name, drop the link, add a dated note (relink when fresh again)
PAUSED_CAMS = {}  # 1113 Whale Pass relinked 2026-12-15 (all four views fresh at 9:45 PM AKST)
cam_html = "\n".join(
    (f'        <li>FAA WeatherCams &mdash; {n} ({d}; free public) &mdash; <em>{PAUSED_CAMS[i]}</em></li>' if i in PAUSED_CAMS else
     f'        <li><a href="https://weathercams.faa.gov/cameras/state/AK/cameraSite/{i}/summary" rel="noopener">FAA WeatherCams &mdash; {n}</a> ({d}; free public; link only)</li>')
    for i, n, d in cams)

desc_e = E(desc)
SRC_TIDES = ", ".join(f'<a href="https://tidesandcurrents.noaa.gov/stationhome.html?id={sid}" rel="noopener">{sid} {E(l)}</a>' for _, _, sid, l, _ in TOWNS)
SRC_CURS = ", ".join(f'<a href="https://tidesandcurrents.noaa.gov/noaacurrents/predictions?id={c}" rel="noopener">{c} {E(l)}</a>' for c, l, _ in CURRENTS)
page = TEMPLATE.format(**{k: v for k, v in globals().items() if isinstance(v, (str, int, float))},
    start=str(start), LD=json.dumps(ld, indent=2, ensure_ascii=False), NAV=nav_html("../"), FOOT=footer_html("../"),
    SPONSOR=sponsor_html("Prince of Wales Island"), SIGNUP=signup_html("Prince of Wales Island", "../", "prince-of-wales-island"),
    AFF=affiliate_html(), ADS=ads_placeholder_html(), NEWS=local_news_html("prince-of-wales-island", "Prince of Wales Island"),
    DAYS=day_tables(), CURS=current_tables(), WX=weather(), COMPARE=compare, FUEL=fuel, CAMS=cam_html, DIR="\n".join(dir_out),
    BK=TOWN[bk], BA_DATE=f"{ba[1].strftime('%A, %B')} {ba[1].day}, {ba[1].year}", BA_H=hstr(ba[2]), BA_T=tstr(ba[1]), BB_H=hstr(bb[2]), BB_T=tstr(bb[1]),
    BD=f"{bd:.1f}", SK=TOWN[sk], SD=f"{sd:.1f}", STRONG=f"{E(strongest[1])} {ckt(strongest[0])}",
    STATIONS=", ".join(sid for _, _, sid, _, _ in TOWNS), BUOYLIST=", ".join(b for b, _ in BUOYS),
    TOWNS_LISTED=", ".join(TOWN_LABEL[k] for k in towns_listed))
(ROOT / "pages" / "prince-of-wales-island-tides.html").write_text(page)
print("pow: wrote", dir_count, "directory rows;", n_proc, "processors; big", bk, round(bd, 1), ba[1], bb[1], "small", sk, round(sd, 1), "daylow", dl)
print("pow: currents max", {c: (k, round(v, 1), str(t)) for c, (k, t, v, d) in cmax.items()}, "offsets", off_rng, "warn", [w[0] for w in warn])
print("pow: obs", {b: bool(o) for b, o in ob.items()})
