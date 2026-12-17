#!/usr/bin/env python3
"""Build/refresh pages/icy-strait-chatham-tides.html (Icy Strait / Cross Sound / Chatham Strait ports overview).
Pulls fresh NOAA CO-OPS hi/lo tide predictions for six stations, NOAA current predictions (slack/max) for four
passes, NWS coastal zone text for six zones, and NDBC realtime obs (stale > 24 h shown as unavailable).
Directory rows come from data/businesses.csv (elfin-cove, pelican, hoonah, gustavus, tenakee-springs, angoon),
de-duplicated and limited to businesses located in those towns. Never invents data.
Throttled (1 s between requests, per-run cache)."""
import re, json, time, urllib.request, datetime, html, csv, sys
from pathlib import Path
from zoneinfo import ZoneInfo
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from directory_snippets import (nav_html, footer_html, signup_html, sponsor_html, affiliate_html,
                                ads_placeholder_html, CATEGORY_LABELS, MARINE_ORDER)
UA = {"User-Agent": "PacificTides (pacifictides.ak@gmail.com)"}
AK = ZoneInfo("America/Anchorage")
E = html.escape
URL = "https://pacifictides-ak.github.io/pages/icy-strait-chatham-tides.html"

TOWNS = [  # (slug, display, NOAA tide station, station label)
 ("elfin-cove", "Elfin Cove", "9452634", "Elfin Cove, Port Althorp"),
 ("pelican", "Pelican", "9452611", "Pelican Harbor, Lisianski Inlet"),
 ("gustavus", "Gustavus", "9452534", "Bartlett Cove, Glacier Bay"),
 ("hoonah", "Hoonah", "9452438", "Hoonah, Port Frederick"),
 ("tenakee-springs", "Tenakee Springs", "9452386", "Tenakee Springs, Tenakee Inlet"),
 ("angoon", "Angoon", "9451895", "Killisnoo (Angoon)"),
]
TOWN = {s: n for s, n, _, _ in TOWNS}
CURRENTS = [  # (NOAA current station, label, area)
 ("PCT4361", "North Inian Pass (middle)", "Cross Sound / Elfin Cove"),
 ("SEA0830", "South Inian Pass (west end)", "Cross Sound / Elfin Cove"),
 ("SEA1003", "Glacier Bay entrance (midchannel)", "Gustavus / Bartlett Cove"),
 ("PCT4106", "Turn Point, Kootznahoo Inlet", "Angoon"),
]
ZONES = [  # west -> east -> south
 ("pkz643", "Outside coast off Pelican &amp; Elfin Cove"), ("pkz022", "Elfin Cove / Pelican / Inian passes"),
 ("pkz021", "Hoonah / Gustavus / Point Adolphus"), ("pkz011", "Gustavus / Bartlett Cove / Glacier Bay"),
 ("pkz032", "Tenakee Springs / Angoon / Point Augusta"), ("pkz033", "Chatham Strait south of Angoon / Peril Strait approaches"),
]
BUOYS = [
 ("CSXA2", "Cape Spencer (CSXA2, Marine Exchange of Alaska, mouth of Cross Sound)"),
 ("GEXA2", "George Island (GEXA2, Port Althorp entrance by Elfin Cove)"),
 ("PEXA2", "Pelican (PEXA2, Marine Exchange of Alaska, Pelican harbor)"),
 ("GUXA2", "Gustavus Dock (GUXA2, Marine Exchange of Alaska)"),
 ("RIXA2", "Rocky Island (RIXA2, Marine Exchange of Alaska, Icy Strait off Hoonah)"),
 ("NKXA2", "Naked Island (NKXA2, east end of Icy Strait)"),
 ("TKEA2", "Tenakee Springs (TKEA2, Marine Exchange of Alaska)"),
 ("PCXA2", "Point Craven (PCXA2, Chatham Strait near Peril Strait)"),
 ("PGXA2", "Point Gardner (PGXA2, south tip of Admiralty Island)"),
 ("46083", "Fairweather Ground buoy (46083, Gulf of Alaska outside Cross Sound)"),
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

# ---------- data ----------
week = {s: preds(sid, 7) for s, _, sid, _ in TOWNS}
long = {s: preds(sid, 35) for s, _, sid, _ in TOWNS}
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
# timing offset of each town's first matching low vs Hoonah in the 8-day window (minutes; + = later)
def offsets(k):
    out = []
    for kind, t, v in week["hoonah"]:
        c = min(week[k], key=lambda x: abs((x[1] - t).total_seconds()))
        if c[0] == kind and abs((c[1] - t).total_seconds()) < 3 * 3600: out.append((c[1] - t).total_seconds() / 60)
    return out
offs = {k: offsets(k) for k, *_ in TOWNS if k != "hoonah"}
off_rng = {k: (int(round(min(v))), int(round(max(v)))) for k, v in offs.items() if v}
cmax = {c: max((x for x in cur[c] if x[0] in ("flood", "ebb")), key=lambda x: x[2]) for c, _, _ in CURRENTS}
fc = {z: forecast(z) for z, _ in ZONES}
ob = {b: obs(b) for b, _ in BUOYS}
warn = [(z, fc[z][0], fc[z][2]) for z, _ in ZONES if fc[z][2]]

# ---------- directory (only businesses located in the six towns; de-duplicated) ----------
ORDER = {s: i for i, (s, *_) in enumerate(TOWNS)}
SKIP = re.compile(r"\((Pelican|Elfin Cove|Hoonah)[ )—,]|Sitka|nearest", re.I)
DIR_CATS = MARINE_ORDER + ["groceries_provisioning", "hardware", "propane", "showers", "laundromats", "post_office_shipping", "medical_clinics", "airport_floatplane"]
seen, rows = set(), []
for r in sorted(csv.DictReader(open(ROOT / "data" / "businesses.csv")), key=lambda r: ORDER.get(r["port_slug"], 99)):
    if r["port_slug"] not in TOWN or r["category"] not in DIR_CATS or SKIP.search(r["name"]): continue
    key = (r["category"], re.sub(r"\W+", "", r["name"].lower()))
    if key in seen: continue
    seen.add(key); rows.append(r)
def listing(it):
    meta = [f'<strong>{TOWN[it["port_slug"]]}</strong>']
    if it.get("phone"): meta.append(f'<a href="tel:{E(it["phone"].replace("-", ""))}">{E(it["phone"])}</a>')
    if it.get("email"): meta.append(f'<a href="mailto:{E(it["email"])}">{E(it["email"])}</a>')
    if it.get("website"): meta.append(f'<a href="{E(it["website"])}" rel="noopener">Website</a>')
    if it.get("address"): meta.append(E(it["address"]))
    cls = "listing featured" if it.get("featured") == "yes" else "listing"
    return f'      <div class="{cls}"><div class="name">{E(it["name"])}</div><div class="meta">{" · ".join(meta)}</div></div>'
dir_out, dir_count = [], 0
for cat in DIR_CATS:
    if cat == "groceries_provisioning": dir_out.append('      <h3 class="dir-cat">Ashore</h3>')
    items = sorted([r for r in rows if r["category"] == cat], key=lambda x: (0 if x.get("featured") == "yes" else 1, ORDER[x["port_slug"]], x["name"].lower()))
    label = "Getting there: ferry, floatplane, air & boat" if cat == "airport_floatplane" else CATEGORY_LABELS[cat]
    dir_out.append(f'      <h4 class="dir-cat" style="font-size:0.95rem;margin-top:0.7rem;">{E(label)}</h4>')
    if not items:
        dir_out.append('      <p class="dir-empty">No verified listing yet in these six towns — <a href="../advertise.html#list-free">list your business free</a>.</p>'); continue
    for it in items: dir_out.append(listing(it)); dir_count += 1
n_proc = sum(1 for r in rows if r["category"] == "seafood_processors")
proc_by = {k: sum(1 for r in rows if r["category"] == "seafood_processors" and r["port_slug"] == k) for k in TOWN}

# ---------- html pieces ----------
def day_tables():
    out = ['<section class="tide-tables">']
    days = sorted({t.date() for k in week for (_, t, _) in week[k]})[:8]
    for d in days:
        out.append(f"<h2>{d.strftime('%A, %B')} {d.day}, {d.year}</h2>")
        out.append('<div style="overflow-x:auto;"><table class="tides">\n<thead><tr><th>Station</th><th>Tides (local time, height above MLLW)</th></tr></thead>\n<tbody>')
        for s, name, sid, label in TOWNS:
            ev = [f"{'H' if kind == 'High' else 'L'} {tstr(t)} {hstr(v)}" for kind, t, v in week[s] if t.date() == d]
            out.append(f"<tr><td><a href=\"{s}-tides.html\">{E(name)}</a><br><span style=\"color:var(--muted);font-size:0.85rem;\">NOAA {sid} {E(label)}</span></td><td>{' · '.join(ev)}</td></tr>")
        out.append("</tbody>\n</table></div>")
    out.append("    </section>")
    return "\n".join(out)
def current_tables():
    out = ['<section class="current-tables" id="currents">',
           '<h2>Tidal currents in the passes — slack water and maximum flood/ebb</h2>',
           f'<p style="color:var(--muted);font-size:0.92rem;">NOAA CO-OPS current predictions (near-surface bin) for {", ".join(f"<a href=\"https://tidesandcurrents.noaa.gov/noaacurrents/predictions?id={c}\" rel=\"noopener\">{c}</a> {E(l)}" for c, l, _ in CURRENTS)}. S = slack, F = max flood, E = max ebb (speed in knots, set in degrees true). Times local (AKST/AKDT). Predictions, not observations; wind, swell and runoff change real currents. Not for navigation. Fetched {fetched}.</p>']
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
        if o:
            out.append(f"      <p><strong>{o[0]}</strong></p>")
            out.append(f'      <p style="color:var(--muted);font-size:0.92rem;">Observation time {o[1].strftime("%Y-%m-%d %H:%M")} AKST (converted to AKST). Attribution: NOAA NDBC station <a href="https://www.ndbc.noaa.gov/station_page.php?station={b}" rel="noopener">{b}</a>. Snapshot fetched {fetched}.</p>')
        else:
            out.append(f'      <p style="color:var(--muted);font-size:0.92rem;">Unavailable: no report in the 24 hours before fetch {fetched}, or realtime file unavailable. Check NOAA NDBC <a href="https://www.ndbc.noaa.gov/station_page.php?station={b}" rel="noopener">{b}</a>.</p>')
    return "\n".join(out)

warn_txt = ""
if warn:
    groups = {}
    for z, n, h in warn: groups.setdefault(" / ".join(h).title(), []).append(z.upper())
    calm = [z.upper() for z, _ in ZONES if not fc[z][2]]
    w = "; ".join(f"<strong>{E(h)}</strong> for {', '.join(zs)}" for h, zs in groups.items())
    warn_txt = f" In the forecasts fetched {fetched}: {w}" + (f"; no headline for {', '.join(calm)}." if calm else ".")
else:
    warn_txt = f" No advisory headline in any of the six zones at fetch ({fetched})."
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
title = "Icy Strait, Cross Sound &amp; Chatham Strait Tides — Elfin Cove, Pelican, Gustavus, Hoonah, Tenakee, Angoon | Pacific Tides"
desc = ("Free tide tables for six northern Southeast Alaska ports side by side (NOAA), slack and max currents for North and South Inian Pass, "
        "the Glacier Bay entrance and Kootznahoo Inlet, six NWS marine zones, buoy obs, a winter fuel-dock schedule and harbor, haul-out and processor contacts.")
ld = {"@context": "https://schema.org", "@graph": [
  {"@type": "WebPage", "@id": URL + "#webpage", "url": URL, "name": html.unescape(title), "description": desc,
   "isPartOf": {"@id": "https://pacifictides-ak.github.io/#website"}, "about": {"@id": URL + "#dataset"}},
  {"@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://pacifictides-ak.github.io/"},
    {"@type": "ListItem", "position": 2, "name": "Icy Strait & Chatham Strait tides & ports", "item": URL}]},
  {"@type": "Dataset", "@id": URL + "#dataset", "name": "Icy Strait, Cross Sound and Chatham Strait tide and current predictions (NOAA 9452634, 9452611, 9452534, 9452438, 9452386, 9451895; PCT4361, SEA0830, SEA1003, PCT4106)",
   "description": "High/low tide and slack/max current predictions for NOAA CO-OPS stations in northern Southeast Alaska. Informational only; not for navigation.",
   "creator": {"@type": "Organization", "name": "NOAA Center for Operational Oceanographic Products and Services (CO-OPS)"},
   "license": "https://www.commerce.gov/page/license-noaa-data", "url": URL,
   "isBasedOn": "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter",
   "spatialCoverage": {"@type": "Place", "name": "Icy Strait, Cross Sound and Chatham Strait, Alaska", "geo": {"@type": "GeoCoordinates", "latitude": 58.0, "longitude": -135.6}}}]}

def st(sid): return f'NOAA <a href="https://tidesandcurrents.noaa.gov/stationhome.html?id={sid}" rel="noopener">{sid}</a>'
def row(cells): return "<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>"
compare = "\n".join([
 row(['<a href="elfin-cove-tides.html"><strong>Elfin Cove</strong></a>', st("9452634") + " Port Althorp", "PKZ022 Cross Sound · PKZ643 outside · PKZ021 Icy Strait", "GEXA2 · CSXA2 · 46083",
      'Community of Elfin Cove <a href="tel:9072392226">907-239-2226</a>, VHF 16; inner &ldquo;Gunk Hole&rdquo; (narrow, shallow entrance &mdash; check the tide) + outer float; first come, first served',
      'Elfin Cove Fuel Dock <a href="tel:9072392208">907-239-2208</a> (short, seasonal hours &mdash; call ahead)', "Two tidal grids (to about 60&nbsp;ft); no travelift", str(proc_by["elfin-cove"]), "Floatplane (Alaska Seaplanes, Ward Air) or boat"]),
 row(['<a href="pelican-tides.html"><strong>Pelican</strong></a>', st("9452611") + " Lisianski Inlet", "PKZ022 Cross Sound · PKZ643 outside", "PEXA2 · GEXA2 · CSXA2",
      'City of Pelican Harbor <a href="tel:9077352202">907-735-2202</a>, VHF 16; daily transient rates; 72-hr limit over 65&nbsp;ft',
      'Pelican Fuels <a href="tel:9077352211">907-735-2211</a>: Mon, Wed, Fri 9&ndash;12 &amp; 1&ndash;4; Sat 9&ndash;12', "Four tidal grids (attended at all times, City Code 14.08.180); no travelift", str(proc_by["pelican"]), "Floatplane, Highliner Express catamaran, occasional AMHS sailings"]),
 row(['<a href="gustavus-tides.html"><strong>Gustavus</strong></a>', st("9452534") + " Bartlett Cove", "PKZ011 Glacier Bay · PKZ021 Icy Strait", "GUXA2 · RIXA2 · CSXA2",
      'City of Gustavus Marine Facilities <a href="tel:9076972451">907-697-2451</a>; State Dock floats are loading-only (2-hr limit); tidal Salmon River harbor; NPS Bartlett Cove dock (VHF 12/16 KWM20)',
      'Gustavus Dray <a href="tel:9076972481">907-697-2481</a> at the dock (summer 5&ndash;9 AM Mon&ndash;Sat; winter on call); Bartlett Cove fuel summer only', "Salmon River ramp (tidal); no travelift", str(proc_by["gustavus"]), "Jet airport (GST, summer Alaska Airlines), floatplane, weekly AMHS"]),
 row(['<a href="hoonah-tides.html"><strong>Hoonah</strong></a>', st("9452438") + " Port Frederick", "PKZ021 Icy Strait · PKZ032 N Chatham", "RIXA2 · GUXA2 · NKXA2",
      'City of Hoonah Harbor <a href="tel:9079453670">907-945-3670</a>, VHF 16/9/14; George Hall Harbor ~230 berths + City Dock',
      'Hoonah Fuel (Hoonah Trading) <a href="tel:9079453211">907-945-3211</a>, VHF 11', '<strong>Hoonah Marine Industrial Center 220-ton Travelift</strong> &mdash; the only travelift in the region', str(proc_by["hoonah"]), "AMHS ferry, airport + seaplane base (Alaska Seaplanes)"]),
 row(['<a href="tenakee-springs-tides.html"><strong>Tenakee Springs</strong></a>', st("9452386") + " Tenakee Inlet", "PKZ032 N Chatham · PKZ033 S Chatham", "TKEA2 · PCXA2 · RIXA2",
      'City harbor <a href="tel:9077362207">907-736-2207</a>, VHF 16; D Float transient, first come ($0.80/ft/day)',
      'Tenakee Fuel Dock <a href="tel:9077362288">907-736-2288</a>: winter Sat, Mon, Wed 10&ndash;2', "None verified in town (nearest: Hoonah HMIC)", str(proc_by["tenakee-springs"]), "AMHS (M/V LeConte), floatplane"]),
 row(['<a href="angoon-tides.html"><strong>Angoon</strong></a>', st("9451895") + " Killisnoo + current PCT4106 Turn Point", "PKZ032 N Chatham · PKZ033 S Chatham", "PCXA2 · PGXA2 · TKEA2",
      'City of Angoon harbormaster <a href="tel:2534531629">253-453-1629</a> (City Hall <a href="tel:9077883653">907-788-3653</a>); transient $0.50/ft/day',
      'Angoon Oil &amp; Gas fueling float <a href="tel:9077883436">907-788-3436</a> (no posted hours &mdash; ask the harbormaster)', "16 &times; 72&nbsp;ft timber tidal grid; nearest lifts Sitka (Peril Strait) or Hoonah", str(proc_by["angoon"]), "AMHS (Killisnoo terminal), floatplane"]),
])
fuel = "\n".join([
 row(['<a href="pelican-tides.html">Pelican</a>', "Pelican Fuels (City)", "Mon, Wed, Fri 9&ndash;12 &amp; 1&ndash;4 · Sat 9&ndash;12", "Closed Tue, Thu, Sun; off-hours callout $50 (holidays $200)", '<a href="https://www.cityofpelican.com/pelicanfuels" rel="noopener">City of Pelican</a>']),
 row(['<a href="tenakee-springs-tides.html">Tenakee Springs</a>', "Tenakee Fuel Dock (City)", "Winter (Labor Day&ndash;Memorial Day): Sat, Mon, Wed 10 AM&ndash;2 PM", "Summer adds Sun &amp; Fri; VHF 16 &ldquo;Tenakee Fuel Dock&rdquo;", '<a href="https://cityoftenakeesprings.org/fuel/" rel="noopener">City of Tenakee Springs</a>']),
 row(['<a href="gustavus-tides.html">Gustavus</a>', "Gustavus Dray (Gustavus Dock)", "Winter (Oct&ndash;Apr): on call", "Summer 5&ndash;9 AM Mon&ndash;Sat; Bartlett Cove dock is summer-only", '<a href="https://gustavusdray.com/marine" rel="noopener">Gustavus Dray</a>']),
 row(['<a href="hoonah-tides.html">Hoonah</a>', "Hoonah Fuel (Hoonah Trading Co.)", "Call or VHF 11", "Auto, marine and heating fuel", '<a href="https://northpacifictrading.com/" rel="noopener">North Pacific Trading</a>']),
 row(['<a href="elfin-cove-tides.html">Elfin Cove</a>', "Elfin Cove Fuel Dock", "Short, seasonal hours", "Hail VHF 16 before coming in; call ahead in winter", "ADF&amp;G harbor sheet; National Fisherman"]),
 row(['<a href="angoon-tides.html">Angoon</a>', "Angoon Oil &amp; Gas fueling float", "No hours posted online", "ADF&amp;G: check fuel status with the harbormaster", '<a href="https://cityofangoon.org/" rel="noopener">City of Angoon</a>']),
])
cur_line = " · ".join(f"{E(l)} {ckt(c)}" for c, l, _ in CURRENTS)
off_line = "; ".join(f"{TOWN[k]} {offtxt(k)}" for k in off_rng)
cur_names = ", ".join(f"{c} {l}" for c, l, _ in CURRENTS)

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{E(desc)}" />
  <link rel="canonical" href="{URL}" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="Pacific Tides" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{E(desc)}" />
  <meta property="og:url" content="{URL}" />
  <meta property="og:image" content="https://pacifictides-ak.github.io/assets/ports/icy-strait-chatham/chatham-strait-crossing-2009-cabinontheroad-web.jpg" />
  <meta name="twitter:card" content="summary_large_image" />
  <script type="application/ld+json">
{json.dumps(ld, indent=2, ensure_ascii=False)}
  </script>
  <link rel="stylesheet" href="../style.css">
</head>
<body class="port port-icy">
{nav_html("../")}
  <main class="wrap">
    <p class="crumb"><a href="../index.html">Directory</a> / Southeast Alaska / Icy Strait, Cross Sound &amp; Chatham Strait</p>
    <div class="icy-mast" role="img" aria-label="Chart-style drawing of Chichagof Island between Cross Sound, Icy Strait and Chatham Strait, with dots for Elfin Cove, Pelican, Gustavus, Hoonah, Tenakee Springs and Angoon"></div>
    <h1>Icy Strait, Cross Sound &amp; Chatham Strait tides &mdash; six ports on one page</h1>
    <p class="lede">
      The northern Inside Passage around Chichagof Island in one place: this week&rsquo;s high and low tides for
      <a href="elfin-cove-tides.html">Elfin Cove</a>, <a href="pelican-tides.html">Pelican</a>, <a href="gustavus-tides.html">Gustavus</a>,
      <a href="hoonah-tides.html">Hoonah</a>, <a href="tenakee-springs-tides.html">Tenakee Springs</a> and <a href="angoon-tides.html">Angoon</a> side by side;
      slack-water times for the four passes that set your schedule; all six National Weather Service marine zones from the outside coast to Chatham Strait; live
      buoy readings; and the harbor, fuel, haul-out and seafood-processor contacts for each town. Times are local (AKST/AKDT). Heights are feet above Mean Lower Low Water (MLLW).
    </p>

    <section class="icy-callout" aria-labelledby="icy-callout-heading">
      <h2 id="icy-callout-heading">Plan by the passes &mdash; and by the fuel dock&rsquo;s calendar</h2>
      <p><strong>The currents are the big story here.</strong> NOAA&rsquo;s strongest predicted currents in the next eight days: {cur_line}.
      Time North and South Inian Pass and Kootznahoo Inlet for slack (tables below), and remember that wind against a strong current builds steep, short seas.</p>
      <p><strong>Tide timing shifts more than in Prince William Sound.</strong> Against Hoonah, matching highs and lows this week run {off_line}.
      The biggest drop in the next five weeks is at <strong>{TOWN[bk]}</strong> on <strong>{ba[1].strftime('%A, %B')} {ba[1].day}, {ba[1].year}</strong>:
      a <strong>{hstr(ba[2])}</strong> high at <strong>{tstr(ba[1])}</strong>, then a <strong>{hstr(bb[2])}</strong> low at <strong>{tstr(bb[1])}</strong> &mdash; about <strong>{bd:.1f}&nbsp;ft</strong>.
      The smallest maximum swing is at {TOWN[sk]} ({sd:.1f}&nbsp;ft), so use your own station for grid work.</p>
      <p><strong>Winter fuel is a calendar, not a given.</strong> Pelican pumps Mon/Wed/Fri/Sat, Tenakee Sat/Mon/Wed 10&ndash;2, Gustavus on call, and Elfin Cove and Angoon have no posted hours &mdash; see the <a href="#icy-fuel">fuel table</a>. Hoonah&rsquo;s 220-ton Travelift is the only lift in the six towns.{warn_txt}</p>
      <p style="color:var(--muted);font-size:0.9rem;">Computed from NOAA CO-OPS tide predictions (9452634, 9452611, 9452534, 9452438, 9452386, 9451895) and current predictions ({cur_names}), {start} onward, plus NWS coastal waters forecast text, fetched {fetched}. Not for navigation.</p>
    </section>

    <section class="port-photo-pair" aria-labelledby="icy-photos-heading">
      <p class="port-photo-pair__label" id="icy-photos-heading">Chatham Strait then &amp; now</p>
      <div class="port-photo-grid">
        <figure class="port-photo port-photo--historic">
          <p class="port-photo__era">Historic</p>
          <img
            src="../assets/ports/icy-strait-chatham/alki-point-augusta-1917-winter-pond-web.jpg"
            alt="Black-and-white photo of the steamship Al-Ki aground and listing on the rocks at Point Augusta, Chatham Strait, in calm water, November 1917"
            loading="lazy" decoding="async" width="768" height="467">
          <figcaption class="port-photo__credit">
            The steamer <em>Al-Ki</em> wrecked on Point Augusta, Chatham Strait, November 1, 1917 &mdash; the same corner where NOAA&rsquo;s Point Augusta current station sits today. Winter &amp; Pond, University of Washington Libraries Special Collections.
            <a href="https://commons.wikimedia.org/wiki/File:Steamboat_AL-KI_wrecked_on_Point_Augusta,_Chatham_Strait,_Alaska,_1917_(AL%2BCA_1629).jpg" rel="noopener">Source</a>
            <span class="port-photo__license port-photo__license--pd">Public domain</span>
          </figcaption>
        </figure>
        <figure class="port-photo port-photo--current port-photo--current-primary">
          <p class="port-photo__era">Current</p>
          <img
            src="../assets/ports/icy-strait-chatham/chatham-strait-crossing-2009-cabinontheroad-web.jpg"
            alt="View from a floatplane wing over grey, calm Chatham Strait toward the snowy mountains of Chichagof Island under heavy winter cloud"
            loading="lazy" decoding="async" width="1000" height="750">
          <figcaption class="port-photo__credit">
            Crossing Chatham Strait by floatplane in February, looking toward Chichagof Island. Photo by Joseph from Cabin On The Road,
            <a href="https://commons.wikimedia.org/wiki/File:Crossing_Chatham_Strait_(3257397928).jpg" rel="noopener">via Wikimedia Commons</a>, resized.
            <span class="port-photo__license"><a href="https://creativecommons.org/licenses/by-sa/2.0/" rel="noopener">CC BY-SA 2.0</a></span>
          </figcaption>
        </figure>
      </div>
    </section>

    <p class="actions">
      <a class="btn" href="https://tidesandcurrents.noaa.gov/noaatidepredictions.html?id=9452438" rel="noopener">NOAA Hoonah</a>
      <a class="btn" href="https://tidesandcurrents.noaa.gov/noaacurrents/predictions?id=PCT4361" rel="noopener">NOAA North Inian Pass</a>
      <a class="btn btn-ghost" href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA chart viewer</a>
      <a class="btn btn-ghost" href="https://www.windy.com/58.0/-135.6" rel="noopener">View on Windy</a>
    </p>

    <aside class="notice">
      <strong>Not for navigation. Not official.</strong> We copy the tide and current predictions below from NOAA CO-OPS for convenience. Always check
      <a href="https://tidesandcurrents.noaa.gov/" rel="noopener">NOAA Tides &amp; Currents</a>
      and current NOAA charts before you work or play on the water. Pacific Tides is not affiliated with or endorsed by NOAA or the National Weather Service.
    </aside>

{sponsor_html("Icy Strait & Chatham Strait")}

    <section id="icy-compare" aria-labelledby="icy-compare-heading">
      <h2 id="icy-compare-heading">Port comparison: stations, zones, harbors</h2>
      <p style="color:var(--muted);font-size:0.92rem;">Station IDs from NOAA MDAPI; zone IDs confirmed with the api.weather.gov zone lookup; harbor facts from each town&rsquo;s harbor and fuel pages (sources and check dates on each port page). Processor counts are verified rows located in that town in our directory, not a census.</p>
      <div style="overflow-x:auto;">
      <table class="tides">
<thead><tr><th>Port</th><th>NOAA tide station</th><th>NWS marine zones</th><th>NDBC obs</th><th>Harbor &amp; harbormaster</th><th>Fuel</th><th>Haul-out</th><th>Seafood processors listed</th><th>Getting there</th></tr></thead>
<tbody>
{compare}
</tbody>
      </table>
      </div>
    </section>

    <section id="icy-fuel" aria-labelledby="icy-fuel-heading">
      <h2 id="icy-fuel-heading">Winter fuel docks: who pumps when</h2>
      <p style="color:var(--muted);font-size:0.92rem;">From each operator&rsquo;s or city&rsquo;s public page as checked for the port pages (Pelican hours effective 2026-09-19; Tenakee and Gustavus checked 2026-11-25/26). Hours change with the season and holidays &mdash; call or hail before you count on fuel.</p>
      <div style="overflow-x:auto;">
      <table class="tides">
<thead><tr><th>Town</th><th>Fuel dock</th><th>Winter days &amp; hours</th><th>Notes</th><th>Source</th></tr></thead>
<tbody>
{fuel}
</tbody>
      </table>
      </div>
    </section>

{day_tables()}
    <p style="color:var(--muted);font-size:0.9rem;">Tide data: NOAA CO-OPS stations 9452634, 9452611, 9452534, 9452438, 9452386 and 9451895 (Killisnoo is subordinate to Juneau), predictions (hi/lo, MLLW, local standard/daylight time). H = high, L = low. Refreshed with each nightly build; snapshot fetched {fetched}.</p>

{current_tables()}

    <section id="marine-weather">
      <h2>Marine weather &amp; cameras</h2>
      <aside class="notice">
        <strong>Not for navigation.</strong> NWS/NDBC data is for information only. Always check official marine forecasts, warnings, and notices before you go.
        Pacific Tides is not affiliated with or endorsed by NOAA or the National Weather Service. Each zone below shows the first four forecast periods; open the official zone forecast for the full text.
        NDBC stations with no report in the last 24 hours are shown as unavailable.
      </aside>
{weather()}
      <h3>Harbor webcams</h3>
      <ul class="news-list">
        <li><a href="https://weathercams.faa.gov/cameras/state/AK/cameraSite/267/summary" rel="noopener">FAA WeatherCams &mdash; Cape Spencer</a> (four views from the light station at the mouth of Cross Sound; free public; link only)</li>
        <li><a href="https://weathercams.faa.gov/cameras/state/AK/cameraSite/232/summary" rel="noopener">FAA WeatherCams &mdash; Gustavus Dock</a> (across Icy Passage and Icy Strait toward Pleasant Island)</li>
        <li><a href="https://weathercams.faa.gov/cameras/state/AK/cameraSite/418/summary" rel="noopener">FAA WeatherCams &mdash; Hoonah</a> (town, Port Frederick and the hills)</li>
        <li><a href="https://weathercams.faa.gov/cameras/state/AK/cameraSite/166/summary" rel="noopener">FAA WeatherCams &mdash; Tenakee Springs</a> (the floats and Tenakee Inlet)</li>
        <li><a href="https://weathercams.faa.gov/cameras/state/AK/cameraSite/251/summary" rel="noopener">FAA WeatherCams &mdash; Angoon</a> (Kootznahoo Inlet and town; one camera in maintenance)</li>
        <li><a href="https://kootznoowoo.com/kootzcam/" rel="noopener">Kootzcam &mdash; Angoon</a> (public live camera on the Kootznoowoo, Inc. site; link only)</li>
      </ul>
      <p style="color:var(--muted);font-size:0.9rem;">The FAA Pelican camera site (172) is not listed here: its last images are from September 2026. All six links were checked {start}; we link only and never rehost images.</p>
      <p class="actions">
        <a class="btn btn-ghost" href="https://www.windy.com/58.0/-135.6" rel="noopener">View on Windy</a>
        <a class="btn btn-ghost" href="https://www.weather.gov/ajk/" rel="noopener">NWS Juneau</a>
        <a class="btn btn-ghost" href="https://www.ndbc.noaa.gov/" rel="noopener">NOAA NDBC</a>
        <a class="btn btn-ghost" href="https://marine.weather.gov/" rel="noopener">NWS Marine Weather</a>
      </p>
    </section>

    <section id="icy-notes" aria-labelledby="icy-notes-heading">
      <h2 id="icy-notes-heading">Region-wide boater notes (official links)</h2>
      <ul class="news-list">
        <li><a href="https://www.nps.gov/glba/planyourvisit/boating.htm" rel="noopener">Glacier Bay National Park boating</a>: May 1&ndash;Sep 30 every vessel must call &ldquo;KWM20 Bartlett Cove&rdquo; on VHF (or 907-697-2627) before entering and leaving park waters; June 1&ndash;Aug 31 private boaters need a permit north of Point Gustavus and Point Carolus.</li>
        <li><a href="https://dot.alaska.gov/amhs/" rel="noopener">Alaska Marine Highway</a>: ferry service to Hoonah, Gustavus, Tenakee Springs and Angoon (Pelican only on occasional sailings).</li>
        <li><a href="https://www.adfg.alaska.gov/index.cfm?adfg=CommercialByAreaSoutheast.main" rel="noopener">ADF&amp;G Southeast commercial fisheries</a>: openers and announcements for the northern Southeast districts.</li>
        <li><a href="https://nauticalcharts.noaa.gov/enconline/enconline.html" rel="noopener">NOAA ENC chart viewer</a> (Cross Sound and Icy Strait are on NOAA chart 17302, Chatham Strait on 17320; we link to NOAA&rsquo;s viewer and do not host charts).</li>
      </ul>
    </section>

    <section class="directory" id="local-directory">
      <h2>Icy Strait &amp; Chatham Strait marine directory</h2>
      <p style="color:var(--muted);font-size:0.92rem;">Harbors, fuel, grids and lifts, marine services, seafood processors, basic shore needs and travel links in Elfin Cove, Pelican, Gustavus, Hoonah, Tenakee Springs and Angoon &mdash; {dir_count} verified public listings ({n_proc} seafood processors) pulled from each port&rsquo;s directory, each with a public source in our data file. Lodging, charters and restaurants are on each port page. <a href="../advertise.html#list-free">List free</a> · <a href="../advertise.html#local">Get featured ($10/mo or $100/yr)</a></p>
      <h3 class="dir-cat">Marine services</h3>
{chr(10).join(dir_out)}
    </section>
    <p style="color:var(--muted);font-size:0.92rem;">Listings are a courtesy, not an endorsement. Basic listings are free; a <a href="../advertise.html#local">Featured listing is $10/month or $100/year</a>. For corrections or a free listing, contact J.L. Miller at <a href="mailto:pacifictides.ak@gmail.com">pacifictides.ak@gmail.com</a> (email only).</p>

    <section class="local-news" id="local-news">
      <h2>Local news — Icy Strait &amp; Chatham Strait</h2>
      <p style="color:var(--muted);font-size:0.92rem;">Plain links to local outlets. Always check the source for the latest. <a href="../advertise.html#news-partner">Local news partners</a> welcome.</p>
      <ul class="news-list">
        <li><a href="https://www.ktoo.org/tag/icy-strait/?utm_source=pacifictides&amp;utm_medium=referral&amp;utm_campaign=icy-strait-chatham-news" rel="noopener">KTOO &mdash; Icy Strait stories</a> (Juneau public media)</li>
        <li><a href="https://www.ktoo.org/tag/glacier-bay/?utm_source=pacifictides&amp;utm_medium=referral&amp;utm_campaign=icy-strait-chatham-news" rel="noopener">KTOO &mdash; Glacier Bay stories</a></li>
        <li><a href="https://www.ktoo.org/tag/hoonah/?utm_source=pacifictides&amp;utm_medium=referral&amp;utm_campaign=icy-strait-chatham-news" rel="noopener">KTOO &mdash; Hoonah stories</a></li>
        <li><a href="https://www.nps.gov/glba/learn/news/index.htm" rel="noopener">Glacier Bay National Park news releases</a></li>
        <li><a href="https://www.juneauempire.com/?utm_source=pacifictides&amp;utm_medium=referral&amp;utm_campaign=icy-strait-chatham-news" rel="noopener">Juneau Empire</a></li>
        <li><a href="https://alaskafirstmedia.com/kinyradio/?utm_source=pacifictides&amp;utm_medium=referral&amp;utm_campaign=icy-strait-chatham-news" rel="noopener">KINY Radio (Juneau)</a></li>
        <li><a href="https://sitkasentinel.com/?utm_source=pacifictides&amp;utm_medium=referral&amp;utm_campaign=icy-strait-chatham-news" rel="noopener">Daily Sitka Sentinel</a></li>
        <li><a href="https://alaskabeacon.com/?utm_source=pacifictides&amp;utm_medium=referral&amp;utm_campaign=icy-strait-chatham-news" rel="noopener">Alaska Beacon</a></li>
      </ul>
    </section>
{signup_html("Icy Strait & Chatham Strait", "../", "icy-strait-chatham")}
{affiliate_html()}
{ads_placeholder_html()}

    <section class="other-alaska-ports" aria-labelledby="other-ports-heading">
      <h2 id="other-ports-heading">Icy Strait, Cross Sound &amp; Chatham Strait port pages</h2>
      <ul>
        <li><a href="elfin-cove-tides.html">Elfin Cove tides</a></li>
        <li><a href="pelican-tides.html">Pelican tides</a></li>
        <li><a href="gustavus-tides.html">Gustavus tides</a></li>
        <li><a href="hoonah-tides.html">Hoonah tides</a></li>
        <li><a href="tenakee-springs-tides.html">Tenakee Springs tides</a></li>
        <li><a href="angoon-tides.html">Angoon tides</a></li>
        <li><a href="kake-tides.html">Kake tides</a></li>
        <li><a href="baranof-warm-springs-tides.html">Baranof Warm Springs tides</a></li>
        <li><a href="prince-of-wales-island-tides.html">Prince of Wales Island tides (9-station overview)</a></li>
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
        <li><a href="port-alexander-tides.html">Port Alexander tides</a></li>
      </ul>
      <h2>Other Alaska ports</h2>
      <ul>
        <li><a href="juneau-tides.html">Juneau tides</a></li>
        <li><a href="auke-bay-tides.html">Auke Bay tides</a></li>
        <li><a href="sitka-tides.html">Sitka tides</a></li>
        <li><a href="haines-tides.html">Haines tides</a></li>
        <li><a href="skagway-tides.html">Skagway tides</a></li>
        <li><a href="yakutat-tides.html">Yakutat tides</a></li>
        <li><a href="petersburg-tides.html">Petersburg tides</a></li>
        <li><a href="kupreanof-tides.html">Kupreanof tides</a></li>
        <li><a href="wrangell-tides.html">Wrangell tides</a></li>
        <li><a href="ketchikan-tides.html">Ketchikan tides</a></li>
        <li><a href="metlakatla-tides.html">Metlakatla tides</a></li>
        <li><a href="craig-tides.html">Craig tides</a></li>
        <li><a href="prince-william-sound-tides.html">Prince William Sound tides</a></li>
        <li><a href="kodiak-tides.html">Kodiak tides</a></li>
        <li><a href="homer-tides.html">Homer tides</a></li>
        <li><a href="seldovia-tides.html">Seldovia tides</a></li>
        <li><a href="dutch-harbor-tides.html">Dutch Harbor tides</a></li>
      </ul>
      <p><a href="../index.html">All Pacific Tides ports</a>
       · <a href="alaska-harbor-fuel-haulout.html">Harbor, fuel &amp; haul-out directory</a></p>
    </section>

    <section class="sources">
      <h2>Sources</h2>
      <ul>
        <li>NOAA CO-OPS tide stations (MDAPI): {", ".join(f'<a href="https://tidesandcurrents.noaa.gov/stationhome.html?id={sid}" rel="noopener">{sid} {E(l)}</a>' for _, _, sid, l in TOWNS)}</li>
        <li>NOAA CO-OPS current stations: {", ".join(f'<a href="https://tidesandcurrents.noaa.gov/noaacurrents/predictions?id={c}" rel="noopener">{c} {E(l)}</a>' for c, l, _ in CURRENTS)} (product=currents_predictions, interval=MAX_SLACK, default near-surface bin)</li>
        <li>Predictions API: <code>api.tidesandcurrents.noaa.gov/api/prod/datagetter</code> (product=predictions, interval=hilo, datum=MLLW, time_zone=lst_ldt)</li>
        <li>NWS Juneau coastal waters forecast zones PKZ643, PKZ022, PKZ021, PKZ011, PKZ032, PKZ033 (text from tgftp.nws.noaa.gov); zones confirmed via the api.weather.gov zone lookup</li>
        <li>NDBC observations: {", ".join(b for b, _ in BUOYS)}</li>
        <li>Harbor and fuel facts: City of Pelican, City of Hoonah, City of Gustavus, City of Tenakee Springs, City of Angoon and Community of Elfin Cove pages; Gustavus Dray; ADF&amp;G harbor sheets (see each port page for check dates)</li>
        <li>Webcams: FAA WeatherCams site API (camera freshness checked {start}); Kootznoowoo, Inc.</li>
        <li>Directory: <code>data/businesses.csv</code> rows for port_slug elfin-cove, pelican, gustavus, hoonah, tenakee-springs and angoon (located in those towns; duplicates removed), each with its public source URL</li>
        <li>Photos: Winter &amp; Pond / University of Washington Libraries (public domain); Joseph from Cabin On The Road (CC BY-SA 2.0) via Wikimedia Commons. Graphics: original Pacific Tides artwork.</li>
      </ul>
    </section>
  </main>
{footer_html("../")}
</body>
</html>
"""
(ROOT / "pages" / "icy-strait-chatham-tides.html").write_text(page)
print("icy: wrote", dir_count, "directory rows;", n_proc, "processors;", proc_by, "big", bk, round(bd, 1), ba[1], bb[1], "small", sk, round(sd, 1))
print("icy: currents max", {c: (k, round(v, 1), str(t)) for c, (k, t, v, d) in cmax.items()}, "offsets", off_rng, "warn", [w[0] for w in warn])
print("icy: obs", {b: bool(o) for b, o in ob.items()})
