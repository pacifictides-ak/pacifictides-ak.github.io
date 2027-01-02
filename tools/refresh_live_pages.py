#!/usr/bin/env python3
"""Nightly refresh of live port pages: NOAA tide tables, NWS zone forecast, NDBC obs.
Surgical: replaces only the tide-tables section and the forecast/obs block. Never invents data."""
import re, json, time, urllib.request, datetime, html, sys
from zoneinfo import ZoneInfo
UA = {"User-Agent": "PacificTides (pacifictides.ak@gmail.com)"}
AK = ZoneInfo("America/Anchorage")
# (slug, tide station, [NWS coastal zones], [NDBC stations])
PORTS = [
 ("petersburg","9451439",["pkz034"],["CDEA2"]),
 ("dutch-harbor","9462611",["pkz771"],["DPXA2"]),
 ("unalaska","9462620",["pkz771"],["DPXA2"]),
 ("kodiak","9457261",["pkz738"],["KGXA2","KDAA2"]),
 ("homer","9455558",["pkz741","pkz742"],["HMSA2","46108","FILA2"]),
 ("valdez","9454240",["pkz720","pkz721","pkz722"],["VDZA2","46060","46061"]),
 ("whittier","9454949",["pkz723","pkz724","pkz726"],["WIXA2","PPXA2","46081"]),
 ("kenai","9455742",["pkz740","pkz742"],["KNXA2","NKTA2","46108"]),
 ("cordova","9454050",["pkz725","pkz710"],["CRVA2","46060","46061"]),
 ("juneau","9452210",["pkz031","pkz013"],["JNEA2","PTLA2","SCXA2"]),
 ("ketchikan","9450460",["pkz036","pkz641"],["KECA2","GIXA2","MRYA2"]),
 ("sitka","9451600",["pkz642","pkz643"],["ITKA2","SHXA2","46084"]),
 ("wrangell","9451204",["pkz036","pkz035"],["WGXA2","SPXA2","CDEA2"]),
 ("yakutat","9453220",["pkz053","pkz651","pkz652"],["YATA2","46083","46082"]),
 ("skagway","9452400",["pkz012","pkz013"],["SKTA2","SKXA2","SKDA2","HAXA2"]),
 ("haines","9452435",["pkz012","pkz013"],["HAXA2","ERXA2","SKXA2"]),
 ("craig","9450551",["pkz641","pkz036"],["CRGA2","46145","CDEA2"]),
 ("elfin-cove","9452634",["pkz022","pkz643","pkz021"],["ELFA2","GEXA2","CSXA2","46083"]),
 ("pelican","9452611",["pkz022","pkz643"],["PEXA2","GEXA2","CSXA2","46083"]),
 ("hoonah","9452438",["pkz021","pkz032"],["RIXA2","GUXA2","NKXA2"]),
 ("gustavus","9452534",["pkz011","pkz021"],["GUXA2","RIXA2","CSXA2"]),
 ("tenakee-springs","9452386",["pkz032","pkz033"],["TKEA2","PCXA2","RIXA2"]),
 ("angoon","9451895",["pkz032","pkz033"],["PCXA2","PGXA2","TKEA2"]),
 ("kake","9451528",["pkz034","pkz033","pkz035"],["FFIA2","PGXA2","CDEA2"]),
 ("port-alexander","9451054",["pkz033","pkz642"],["PLXA2","CDEA2","46084"]),
 ("baranof-warm-springs","9451625",["pkz032","pkz033"],["PGXA2","PCXA2","ITKA2"]),
 ("point-baker-port-protection","9451095",["pkz035","pkz036"],["CDEA2","WGXA2"]),
 ("thorne-bay","9450625",["pkz036","pkz035"],["SPXA2","GIXA2","CRGA2"]),
 ("hydaburg","9450364",["pkz641","pkz036"],["CRGA2","46145","46205"]),
 ("coffman-cove","9450906",["pkz036","pkz035"],["SPXA2","WGXA2","CDEA2"]),
 ("klawock","9450618",["pkz641","pkz036"],["CRGA2","46145","46205"]),
 ("hollis","9450544",["pkz036"],["SPXA2","GIXA2","WGXA2"]),
 ("naukati-bay","9450817",["pkz641","pkz035"],["CRGA2","CDEA2","SPXA2"]),
 ("kasaan","9450581",["pkz036"],["SPXA2","GIXA2","WGXA2"]),
 ("whale-pass","9450938",["pkz036"],["WGXA2","CDEA2","SPXA2"]),
 ("edna-bay","9450859",["pkz641","pkz035"],["CDEA2","CRGA2","46145"]),
 ("auke-bay","9452263",["pkz031","pkz013"],["SRXA2","ABYA2","PTLA2"]),
 ("kupreanof","9451434",["pkz034","pkz035"],["FFIA2","WGXA2","CDEA2"]),
 ("metlakatla","9450314",["pkz036","pkz641"],["SXXA2","MRYA2","46145"]),
 ("seldovia","9455500",["pkz741","pkz742"],["OVIA2","FILA2","46108"]),
 ("ninilchik","9455653",["pkz742","pkz740"],["KNXA2","NKTA2","46108"]),
 ("anchor-point","9455606",["pkz742","pkz741"],["HMRA2","46108","HMSA2"]),
 ("chenega-bay","9454764",["pkz726"],["PPXA2","WIXA2","46081"]),
 ("saxman","9450460",["pkz036","pkz641"],["SXXA2","KECA2","GIXA2"]),
 ("tatitlek","9454374",["pkz722","pkz725"],["BLIA2","46060","POTA2"]),
 ("halibut-cove","9455556",["pkz741","pkz742"],["HMSA2","46108","FILA2"]),
 ("nikiski","9455760",["pkz740","pkz742"],["NKTA2","KNXA2","46108"]),
 ("port-mackenzie","9455934",["pkz740"],["APMA2","NKTA2","46108"]),
 ("port-lions","9457391",["pkz737","pkz738","pkz736"],["KGXA2","KMXA2","46077"]),
 ("ouzinkie","9457287",["pkz737","pkz738","pkz736"],["KGXA2","KMXA2","46077"]),
 ("old-harbor","9457527",["pkz732","pkz734"],["ALIA2","46078","WFXA2"]),
 ("larsen-bay","9457724",["pkz738"],["46077","ALIA2","WFXA2"]),
 ("karluk","9457724",["pkz738"],["46077","ALIA2","WFXA2"]),
 ("akhiok","9457773",["pkz750"],["ALIA2","46077","46078"]),
 ("alitak","9457804",["pkz750"],["ALIA2","46077","46078"]),
 ("sand-point","9459450",["pkz752"],["SNDA2","46075","KGCA2"]),
]
# Optional NOAA current-prediction tables (slug -> (station id, label)); page must contain <section class="current-tables" ...>
CURRENTS = {
 "angoon": ("PCT4106", "Turn Point, Kootznahoo Inlet"),
 "kake": ("PCT3711", "Devils Elbow, Rocky Pass"),
 "port-alexander": ("PCT4061", "Cape Ommaney Light, 5 miles east of"),
 "baranof-warm-springs": ("PCT4081", "Point Gardner Light, 2 miles west of"),
 # optional 3rd element = NOAA bin (SEA0604 has no bin 1; bin 12 is the API default, ~30 ft)
 "point-baker-port-protection": ("SEA0604", "Helm Rock, Sumner Strait off Point Baker", "12"),
 "thorne-bay": ("PCT3026", "Narrow Point, Clarence Strait"),
 "hydaburg": ("PCT3256", "Sukkwan Narrows"),
 "coffman-cove": ("PCT3036", "Lincoln Rock Light, 1 mile west from"),
 "klawock": ("SEA0901", "Fish Egg Island, N of, Klawock Narrows", "5"),
 "hollis": ("SEA0709", "Happy Harbor, Kasaan Island, Kasaan Bay", "14"),
 "naukati-bay": ("PCT3456", "Tuxekan Passage, 0.2 mile S of Tuxekan"),
 "kasaan": ("SEA0709", "Happy Harbor, Kasaan Island, Kasaan Bay", "14"),
 "whale-pass": ("PCT3161", "Kashevarof Passage, north entrance"),
 "edna-bay": ("SEA0622", "Warren Channel"),
 # SEA0815 Coghlan Island (nearest) is "weak and variable"; Saginaw Channel bin 1 is the route north
 "auke-bay": ("SEA0818", "Saginaw Channel, 2 miles E of Point Retreat", "1"),
 # Turn Point (subordinate to SEA0103 bin 8) is the strongest-current reach of the north Narrows
 "kupreanof": ("PCT3796", "Turn Point, Wrangell Narrows"),
 # PCT2886 Village Point (nearest) is weak and variable with no predictions; Wharburton Island is the Port Chester approach
 "metlakatla": ("PCT2891", "Wharburton (Warburton) Island, Port Chester approach"),
 # COI0513 is a 2005 survey site in Seldovia Bay; bin 5 (16 ft) is the NOAA API default
 "seldovia": ("COI0513", "Seldovia Bay", "5"),
 "ninilchik": ("PCT4976", "Ninilchik Harbor, northwest of", "1"),
 # COI1203 default bin is 15 (12 ft, near surface); bin 1 is 104 ft
 "anchor-point": ("COI1203", "Anchor Point, west of", "15"),
 # PWS0715 default bin is 12 (14 ft, near surface)
 "chenega-bay": ("PWS0715", "Sawmill Bay Entrance, Evans Island", "12"),
 # PCT2781 Saxman Spire (subordinate to SEA0103 bin 8); gentle, ~1 kt ebb in December
 "saxman": ("PCT2781", "Saxman Spire, 0.2 mile south of, Tongass Narrows"),
 # PWS0738 Tatitlek Narrows and 5 nearby PCT stations are weak/variable with no predictions; Finski Point bin 19 (13 ft) is nearest harmonic
 "tatitlek": ("PWS0744", "Finski Point, Valdez Arm", "19"),
 # COI0422 Glacier Spit (NOAA label Glacier Split), Cook Inlet 2004 survey, bin 21 (14 ft)
 "halibut-cove": ("COI0422", "Glacier Spit, Kachemak Bay", "21"),
 # COI0801 Tesoro Pier, N of, Cook Inlet 2008 survey, bin 7 (15 ft)
 "nikiski": ("COI0801", "Tesoro Pier, N of", "7"),
 # COI0211 Port MacKenzie (subordinate to COI0301 bin 9), bin 7 (13 ft)
 "port-mackenzie": ("COI0211", "Port MacKenzie, Knik Arm", "7"),
 # KOD0932 Shag Rocks (Kodiak Island 2009 survey), bin 23 (24 ft depth, shallowest QC=1 bin)
 "port-lions": ("KOD0932", "Shag Rocks, Whale Passage entrance", "23"),
 # KOD0933 Narrow Strait, off Ouzinkie Point (Kodiak Island 2009 survey), bin 12 (12 ft depth, shallowest QC=1 bin)
 "ouzinkie": ("KOD0933", "Narrow Strait, off Ouzinkie Point", "12"),
 # KOD0924 Larsen Bay, Uyak Bay (Kodiak Island 2009 survey), bin 9 (7 ft depth, NOAA API default)
 "larsen-bay": ("KOD0924", "Larsen Bay, Uyak Bay", "9"),
 "karluk": ("KOD0922", "Cape Grant, Shelikof Strait", "22"),
 # KOD0918 Cape Trinity (Kodiak Island 2009 survey), bin 25 (27 ft depth, NOAA API default)
 "akhiok": ("KOD0918", "Cape Trinity", "25"),
 # KOD0918 Cape Trinity, bin 25 (27 ft depth), nearest current station to Alitak / Lazy Bay
 "alitak": ("KOD0918", "Cape Trinity", "25"),
 "sand-point": ("PCT5406", "Popof Strait"),
}
# Heading labels for NDBC stations (used when the page has no existing heading for that station)
BUOY_NAMES = {
 "OVIA2": "Seldovia (OVIA2, NOAA 9455500 water-level station on the City Dock)",
 "HMSA2": "Homer Spit (HMSA2, Marine Exchange of Alaska)",
 "46108": "Lower Cook Inlet buoy (46108, Alaska Ocean Observing System)",
 "FILA2": "Flat Island Light (FILA2)",
 "KGXA2": "Kodiak Gull Island (KGXA2, Marine Exchange of Alaska)",
 "KMXA2": "Kodiak Matson Crane (KMXA2, Marine Exchange of Alaska)",
 "46077": "Shelikof Strait buoy (46077, NDBC)",
 "VDZA2": "Valdez (VDZA2, NOAA 9454240)",
 "46060": "West Orca Bay buoy (46060)",
 "46061": "Seal Rocks buoy (46061, Hinchinbrook Entrance)",
 "BLIA2": "Bligh Reef Light (BLIA2, Valdez Arm)",
 "POTA2": "Potato Point (POTA2, Valdez Narrows entrance)",
 "WIXA2": "Whittier AMHS terminal (WIXA2)",
 "PPXA2": "Point Pigot (PPXA2)",
 "46081": "Western Prince William Sound buoy (46081)",
 "KNXA2": "Kenai (KNXA2, Marine Exchange of Alaska)",
 "APMA2": "Anchorage Port (APMA2, across Knik Arm)",
 "NKTA2": "Nikiski (NKTA2, NOAA 9455760)",
 "CRVA2": "Cordova (CRVA2, NOAA 9454050)",
 "JNEA2": "Juneau (JNEA2, NOAA 9452210)",
 "PTLA2": "Portland Island (PTLA2, off Auke Bay)",
 "SRXA2": "Statter Harbor (SRXA2, Marine Exchange of Alaska, Auke Bay)",
 "ABYA2": "Auke Bay Lab Dock (ABYA2, NWS Juneau)",
 "SCXA2": "Scull Island (SCXA2, Stephens Passage)",
 "KECA2": "Ketchikan (KECA2, NOAA 9450460)",
 "GIXA2": "Guard Island (GIXA2, Marine Exchange of Alaska, north end of Tongass Narrows)",
 "SXXA2": "Saxman Landing (SXXA2, Marine Exchange of Alaska)",
 "MRYA2": "Mary Island (MRYA2, Marine Exchange of Alaska, Revillagigedo Channel)",
 "ITKA2": "Sitka (ITKA2, NOAA 9451600)",
 "SHXA2": "Sitka Harbor (SHXA2, Marine Exchange of Alaska)",
 "46084": "Cape Edgecumbe buoy (46084, 25 NM SSW of Cape Edgecumbe)",
 "WGXA2": "Wrangell Harbor (WGXA2, Marine Exchange of Alaska)",
 "SPXA2": "Ship Island (SPXA2, Marine Exchange of Alaska, Clarence Strait)",
 "CDEA2": "Cape Decision (CDEA2, NWS, mouth of Sumner Strait)",
 "YATA2": "Yakutat (YATA2, NOAA 9453220, Monti Bay)",
 "46083": "Fairweather Ground buoy (46083, offshore SE of Yakutat)",
 "46082": "Cape Suckling buoy (46082, Gulf of Alaska west of Icy Bay)",
 "SKTA2": "Skagway (SKTA2, NOAA 9452400, Taiya Inlet)",
 "SKXA2": "Skagway Harbor (SKXA2, Marine Exchange of Alaska)",
 "SKDA2": "Skagway Ore Dock (SKDA2)",
 "HAXA2": "Haines Harbor (HAXA2, about 13 NM down Lynn Canal)",
 "ERXA2": "Eldred Rock (ERXA2, Marine Exchange of Alaska, mid-Lynn Canal)",
 "CRGA2": "Craig (CRGA2, NWS Juneau, Craig waterfront)",
 "46145": "Central Dixon Entrance buoy (46145, Environment and Climate Change Canada, about 70 NM SE)",
 "ELFA2": "Elfin Cove (ELFA2, NOAA 9452634 water-level station)",
 "GEXA2": "George Island (GEXA2, Marine Exchange of Alaska, Port Althorp entrance)",
 "CSXA2": "Cape Spencer (CSXA2, Marine Exchange of Alaska, mouth of Cross Sound)",
 "PEXA2": "Pelican (PEXA2, Marine Exchange of Alaska, Pelican harbor)",
 "RIXA2": "Rocky Island (RIXA2, Marine Exchange of Alaska, Icy Strait, about 13 NM ENE)",
 "GUXA2": "Gustavus Dock (GUXA2, Marine Exchange of Alaska, about 20 NM NNW across Icy Strait)",
 "TKEA2": "Tenakee Springs (TKEA2, Marine Exchange of Alaska, at the Tenakee waterfront)",
 "PCXA2": "Point Craven (PCXA2, Marine Exchange of Alaska, Chatham Strait near Peril Strait, about 22 NM SSE)",
 "NKXA2": "Naked Island (NKXA2, Marine Exchange of Alaska, east end of Icy Strait, about 18 NM ENE)",
 "PGXA2": "Point Gardner (PGXA2, Marine Exchange of Alaska, south tip of Admiralty Island)",
 "FFIA2": "Five Fingers (FFIA2, NDBC station at Five Finger Light, Frederick Sound)",
 "46205": "West Dixon Entrance buoy (46205, Environment and Climate Change Canada, off Haida Gwaii)",
 "PLXA2": "Port Alexander (PLXA2, NOAA 9451054 water-level station in the harbor)",
 "HMRA2": "Homer, Kachemak Bay Reserve (HMRA2, about 17 NM south)",
 "ALIA2": "Alitak (ALIA2, NOAA 9457804, south end of Kodiak Island, about 36 NM SW)",
 "46078": "Albatross Bank buoy (46078, NDBC, Gulf of Alaska south of Kodiak Island)",
 "WFXA2": "Womens Bay Fuel Pier (WFXA2, Marine Exchange of Alaska, near Kodiak)",
}
BUOY_NAMES.update({
 "SNDA2": "Sand Point (SNDA2, NOAA 9459450, Popof Island)",
 "46075": "Shumagin Islands buoy (46075, NDBC, about 85 NM south of Sand Point)",
 "KGCA2": "King Cove (KGCA2, NOAA 9459881, about 120 km west)",
})

def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r: return r.read().decode("utf-8","replace")
cache = {}
def cached(url):
    if url not in cache: cache[url] = get(url); time.sleep(1)
    return cache[url]
now = datetime.datetime.now(AK)
start = (now + datetime.timedelta(days=1)).date() if now.hour >= 18 else now.date()
def tides(station):
    b = start.strftime("%Y%m%d"); e = (start+datetime.timedelta(days=7)).strftime("%Y%m%d")
    u = (f"https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?product=predictions&application=PacificTides"
         f"&begin_date={b}&end_date={e}&datum=MLLW&station={station}&time_zone=lst_ldt&units=english&interval=hilo&format=json")
    d = json.loads(cached(u))
    preds = d["predictions"]
    days = {}
    for p in preds:
        t = datetime.datetime.strptime(p["t"], "%Y-%m-%d %H:%M")
        days.setdefault(t.date(), []).append((("High" if p["type"]=="H" else "Low"), t, float(p["v"])))
    out = ['<section class="tide-tables">']
    for dte in sorted(days)[:8]:
        out.append(f"<h2>{dte.strftime('%A, %B')} {dte.day}, {dte.year}</h2>")
        out.append('<table class="tides">\n<thead><tr><th>Tide</th><th>Time (local)</th><th>Height (MLLW)</th></tr></thead>\n<tbody>')
        for k,t,v in days[dte]:
            out.append(f"<tr><td>{k}</td><td>{t.strftime('%I:%M %p').lstrip('0')}</td><td>{(0.0 if abs(v)<0.05 else v):.1f} ft</td></tr>")
        out.append("</tbody>\n</table>")
    out.append("    </section>")
    return "\n".join(out), len(preds)
def currents(station, label, bin=None):
    b = start.strftime("%Y%m%d"); e = (start+datetime.timedelta(days=7)).strftime("%Y%m%d")
    u = (f"https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?product=currents_predictions&application=PacificTides"
         f"&begin_date={b}&end_date={e}&station={station}&time_zone=lst_ldt&units=english&interval=MAX_SLACK&format=json"
         + (f"&bin={bin}" if bin else ""))
    lid = f"{station}_{bin or 1}"
    cp = json.loads(cached(u))["current_predictions"]["cp"]
    days = {}
    for p in cp:
        t = datetime.datetime.strptime(p["Time"], "%Y-%m-%d %H:%M")
        v = float(p["Velocity_Major"])
        kind = {"flood": "Max flood", "ebb": "Max ebb", "slack": "Slack"}.get(p["Type"], p["Type"].title())
        if p["Type"] == "flood": d = f"{abs(v):.1f} kt toward {int(round(float(p['meanFloodDir'])))}°"
        elif p["Type"] == "ebb": d = f"{abs(v):.1f} kt toward {int(round(float(p['meanEbbDir'])))}°"
        else: d = "—"
        days.setdefault(t.date(), []).append((kind, t, d))
    out = [f'<section class="current-tables" id="currents">',
           f'<h2>Tidal currents — {html.escape(label)} (NOAA {station})</h2>',
           f'<p style="color:var(--muted);font-size:0.92rem;">Slack water and maximum flood/ebb from NOAA CO-OPS current predictions for station <a href="https://tidesandcurrents.noaa.gov/noaacurrents/predictions?id={lid}" rel="noopener">{station}</a> ({html.escape(label)}). Times local (AKST/AKDT). Predictions, not observations; wind and runoff change real currents. Not for navigation. Fetched {fetched}.</p>']
    for dte in sorted(days)[:8]:
        out.append(f"<h3>{dte.strftime('%A, %B')} {dte.day}, {dte.year}</h3>")
        out.append('<table class="tides currents">\n<thead><tr><th>Event</th><th>Time (local)</th><th>Speed &amp; set</th></tr></thead>\n<tbody>')
        for k,t,d in days[dte]:
            out.append(f"<tr><td>{k}</td><td>{t.strftime('%I:%M %p').lstrip('0')}</td><td>{d}</td></tr>")
        out.append("</tbody>\n</table>")
    out.append("    </section>")
    return "\n".join(out)
# Marine forecasts from the NWS API (api.weather.gov); falls back to the NWS text product if the API is unavailable.
NWS_OFFICES = ["AER", "AJK", "AEG", "YAK", "ALU"]  # Anchorage, Juneau and their regional marine forecast products
nws_api_zones = None
def load_nws_api():
    global nws_api_zones
    if nws_api_zones is not None: return nws_api_zones
    nws_api_zones = {}
    for office in NWS_OFFICES:
        try:
            listing = json.loads(cached(f"https://api.weather.gov/products/types/CWF/locations/{office}"))["@graph"]
            for item in listing[:2]:
                prod = json.loads(cached(item["@id"]))
                issued = datetime.datetime.fromisoformat(prod["issuanceTime"])
                for blk in prod.get("productText", "").split("$$"):
                    m = re.search(r"^[ \t]*((?:P[KZ]Z\d{3}[>PKZ\d-]*)-\d{6}-)[ \t]*\n(.*)$", blk.strip(), re.S | re.M)
                    if not m: continue
                    ids = re.findall(r"PKZ(\d{3})(?:>(\d{3}))?", m.group(1))
                    zones = []
                    for a, b in ids:
                        zones += [f"PKZ{n:03d}" for n in range(int(a), int(b or a)+1)]
                    for z in zones:
                        prev = nws_api_zones.get(z)
                        if not prev or issued > prev[0]:
                            nws_api_zones[z] = (issued, m.group(2).strip(), item["@id"])
        except Exception as e:
            print("NWS API warning:", office, e, file=sys.stderr)
    return nws_api_zones

forecast_sources = {}
def api_parse(zone):
    data = load_nws_api().get(zone.upper())
    if not data: return None
    issued_dt, text, link = data
    if datetime.datetime.now(datetime.timezone.utc) - issued_dt > datetime.timedelta(days=2): return None
    blk = text.split("\n")
    if len(blk) < 3: return None
    name = blk[0].strip().rstrip("-"); issued = blk[1].strip()
    body = "\n".join(blk[2:]).strip()
    heads = re.findall(r"^\.\.\.(.+?)\.\.\.$", body, re.M)
    per = re.findall(r"^(\.[A-Z][A-Z ]+\.\.\..*?)(?=^\.[A-Z]|\Z)", body, re.S | re.M)
    per = [" ".join(p.split()) for p in per]
    if not per: return None
    forecast_sources[zone] = link
    return name, issued, heads, per

alert_cache = {}
def nws_alerts(zone):
    Z = zone.upper()
    if Z not in alert_cache:
        try:
            d = json.loads(cached(f"https://api.weather.gov/alerts/active?zone={Z}"))
            out = []
            props = [f.get("properties", {}) for f in d.get("features", [])]
            current = datetime.datetime.now(datetime.timezone.utc)
            for p in props:
                h = p.get("headline") or p.get("event")
                exp = p.get("expires")
                # Drop an expired alert message when a newer alert of the same type supersedes it.
                if exp and datetime.datetime.fromisoformat(exp) < current:
                    newer = [q for q in props if q.get("event") == p.get("event") and (q.get("sent") or "") > (p.get("sent") or "")]
                    if newer: continue
                if h and h not in out: out.append(h)
            alert_cache[Z] = out
        except Exception as e:
            print("NWS alerts warning:", Z, e, file=sys.stderr)
            alert_cache[Z] = None
    return alert_cache[Z]

def forecast(zone):
    api = api_parse(zone)
    if api: return api
    return text_forecast(zone)
def text_forecast(zone):
    txt = cached(f"https://tgftp.nws.noaa.gov/data/forecasts/marine/coastal/pk/{zone}.txt")
    ex = re.search(r"^Expires:(\d{12})", txt, re.M)
    if ex:
        exp = datetime.datetime.strptime(ex.group(1), "%Y%m%d%H%M").replace(tzinfo=datetime.timezone.utc)
        if exp < datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=2):
            raise RuntimeError(f"stale NWS product {zone} (expired {exp:%Y-%m-%d}); zone may have been renumbered")
    m = re.search(rf"^{zone.upper()}-\d+-\n(.*?)\n\$\$", txt, re.S|re.M)
    blk = m.group(1).strip().split("\n")
    name = blk[0].rstrip("-"); issued = blk[1].strip()
    body = "\n".join(blk[2:]).strip()
    heads = re.findall(r"^\.\.\.(.+?)\.\.\.$", body, re.M)
    per = re.findall(r"^(\.[A-Z][A-Z ]+\.\.\..*?)(?=^\.[A-Z]|\Z)", body, re.S|re.M)
    per = [" ".join(p.split()) for p in per]
    if not per: raise RuntimeError("no periods "+zone)
    return name, issued, heads, per
obs_cache = {}
def obs(st):
    if st not in obs_cache:
        obs_cache[st] = _obs(st)
        time.sleep(1)
    return obs_cache[st]
def _obs(st):
    try: txt = get(f"https://www.ndbc.noaa.gov/data/realtime2/{st}.txt")
    except Exception: return None
    rows = [l.split() for l in txt.splitlines() if not l.startswith("#")]
    if not rows: return None
    r = rows[0]
    t = datetime.datetime(int(r[0]),int(r[1]),int(r[2]),int(r[3]),int(r[4]),tzinfo=datetime.timezone.utc).astimezone(AK)
    if datetime.datetime.now(AK) - t > datetime.timedelta(hours=24):
        return None  # stale report (buoy adrift/offline); show "unavailable" rather than old values
    parts=[]
    if r[5]!="MM": parts.append(f"wind {r[5]}°")
    if r[6]!="MM": parts.append(f"{float(r[6])*1.94384:.0f} kt")
    if r[7]!="MM": parts.append(f"gust {float(r[7])*1.94384:.0f} kt")
    if r[8]!="MM": parts.append(f"seas {float(r[8])*3.28084:.1f} ft")
    if r[13]!="MM": parts.append(f"air {float(r[13])*9/5+32:.0f}°F")
    if r[12]!="MM": parts.append(f"{r[12]} hPa")
    if len(r)>14 and r[14]!="MM": parts.append(f"water {float(r[14])*9/5+32:.0f}°F")
    if not parts: return None
    return ", ".join(parts), t
fetched = now.strftime("%Y-%m-%d %H:%M AKST")
report=[]
only = set(sys.argv[1:])
for slug, station, zones, buoys in PORTS:
    if only and slug not in only: continue
    path=f"pages/{slug}-tides.html"; s=open(path).read()
    tt, n = tides(station)
    s, k = re.subn(r'[ \t]*<section class="tide-tables">.*?</section>', tt, s, count=1, flags=re.S)
    assert k==1, slug
    if slug in CURRENTS:
        ct = currents(*CURRENTS[slug])
        s, k = re.subn(r'[ \t]*<section class="current-tables".*?</section>', ct, s, count=1, flags=re.S)
        assert k==1, slug+" currents"
    fc = []
    issued_all = []
    for zone in zones:
        name, issued, heads, per = forecast(zone)
        issued_all.append(issued)
        Z=zone.upper()
        fc += [f'      <h3>NWS marine forecast — {html.escape(name)} ({Z})</h3>',
      f'      <p style="color:var(--muted);font-size:0.92rem;">Issued {html.escape(issued)}. Snapshot fetched {fetched} from ' + (f'<a href="{html.escape(forecast_sources[zone])}" rel="noopener">National Weather Service API (api.weather.gov)</a>' if zone in forecast_sources else 'National Weather Service text product') + f'. <a href="https://marine.weather.gov/MapClick.php?zoneid={Z}&amp;TextType=1" rel="noopener">Official zone forecast</a> · <a href="https://tgftp.nws.noaa.gov/data/forecasts/marine/coastal/pk/{zone}.txt" rel="noopener">Raw text</a></p>',]
        for h in heads: fc.append(f"<p><strong>...{html.escape(h)}...</strong></p>")
        alerts = nws_alerts(zone)
        if alerts is None:
            fc.append(f'      <p style="color:var(--muted);font-size:0.92rem;">Active alerts for {Z} could not be retrieved at this refresh; check the <a href="https://marine.weather.gov/MapClick.php?zoneid={Z}&amp;TextType=1" rel="noopener">official NWS forecast</a>.</p>')
        elif alerts:
            fc.append(f'      <p><strong>NWS active alerts — {Z}:</strong></p>')
            fc.append('      <ul class="forecast-alerts">')
            for a in alerts: fc.append(f"        <li>{html.escape(a)}</li>")
            fc.append('      </ul>')
            fc.append(f'      <p style="color:var(--muted);font-size:0.92rem;">Alerts: <a href="https://api.weather.gov/alerts/active?zone={Z}" rel="noopener">National Weather Service API</a>. Snapshot fetched {fetched}.</p>')
        else:
            fc.append(f'      <p style="color:var(--muted);font-size:0.92rem;">No active alerts listed for {Z} by <a href="https://api.weather.gov/alerts/active?zone={Z}" rel="noopener">National Weather Service API</a> at {fetched}.</p>')
        fc.append('      <ul class="forecast-periods">')
        for p in per: fc.append(f"        <li>{html.escape(p)}</li>")
        fc.append("      </ul>")
    oks = []
    for buoy in buoys:
        m = re.search(rf'<h3>Nearby NDBC observation — (.*?{buoy}.*?)</h3>', s)
        label = m.group(1) if m else BUOY_NAMES.get(buoy, buoy)
        fc.append(f"      <h3>Nearby NDBC observation — {label}</h3>")
        o = obs(buoy)
        oks.append(bool(o))
        if o:
            fc.append(f"      <p><strong>{o[0]}</strong></p>")
            fc.append(f'      <p style="color:var(--muted);font-size:0.92rem;">Observation time {o[1].strftime("%Y-%m-%d %H:%M")} AKST (converted to AKST). Attribution: NOAA NDBC station <a href="https://www.ndbc.noaa.gov/station_page.php?station={buoy}" rel="noopener">{buoy}</a>. Snapshot fetched {fetched}.</p>')
        else:
            fc.append(f'      <p style="color:var(--muted);font-size:0.92rem;">Live values not cached on this page (no report in the 24 hours before fetch {fetched}, or realtime file unavailable). Check the station page for current wind/seas: NOAA NDBC <a href="https://www.ndbc.noaa.gov/station_page.php?station={buoy}" rel="noopener">{buoy}</a>. Also <a href="https://www.ndbc.noaa.gov/" rel="noopener">NDBC home</a>.</p>')
    s, k = re.subn(r'[ \t]*<h3>NWS marine forecast.*?(?=[ \t]*<h3>Harbor webcams</h3>)', "\n".join(fc)+"\n", s, count=1, flags=re.S)
    assert k==1, slug
    open(path,"w").write(s)
    report.append((slug, n, issued_all, oks))
for r in report: print(r)
# Prince William Sound overview (multi-station page) has its own builder; rebuild it on full runs.
if not only or "prince-william-sound" in only:
    import subprocess, os
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_pws_overview.py")], check=True)
# Icy Strait / Cross Sound / Chatham Strait overview (multi-station page) has its own builder; rebuild it on full runs.
if not only or "icy-strait-chatham" in only:
    import subprocess, os
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_icy_chatham_overview.py")], check=True)
# Prince of Wales Island overview (multi-station page) has its own builder; rebuild it on full runs.
if not only or "prince-of-wales-island" in only:
    import subprocess, os
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_pow_overview.py")], check=True)
