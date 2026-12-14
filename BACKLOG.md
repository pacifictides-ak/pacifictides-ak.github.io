# Pacific Tides — phased nightly backlog

Ship **one** useful page per night. Prefer official sources; never invent data.
Master port inventory: [`data/ports.csv`](data/ports.csv) (generated 2026-11-05).
Station IDs verified against NOAA MDAPI `/stations.json?type=tidepredictions`
(U.S.) or CHS IWLS `/api/v1/stations` (BC). Re-verify before shipping if a
station looks stale. Rows marked `UNKNOWN` must be resolved before a tide page ships.

**Audiences (all phases):** recreational boaters & anglers · independent vessel owners
& operators · commercial fishermen · company vessels & fleet operators · coastal /
maritime businesses.

**Monetization keys:** `aff` = affiliate gear/services · `sponsor` = local harbor /
lodge / marine business · `fleet` = fleet planning / B2B services · `reg` = traffic
magnet via regs/safety (monetize via related pages).

**Build order:** high-demand hubs first (Dutch Harbor, Kodiak, Anchorage, Seattle,
SF/LA/SD, Astoria, Newport, Eureka…) → fill Alaska regions (SE → Southcentral →
**Kodiak Island** → **Aleutian Chain & Alaska Peninsula** → Bristol Bay → Arctic) →
WA/OR/CA remaining ports → BC (CHS). Interleave harbor/fleet directory pages once
traffic exists.

**Coverage:** 254 port communities — AK 91, BC 46, WA 46, OR 25, CA 46. Tide station gaps: 4.

---

## Phase 0 — Done

- [x] Petersburg, AK tides — NOAA `9451439` · aff/sponsor
- [x] Dutch Harbor / Amaknak, AK tides — NOAA `9462611` · fleet + sponsor + aff
- [x] Unalaska, AK tides — NOAA `9462620` · fleet + sponsor + aff
- [x] Kodiak, AK tides — NOAA `9457261` · fleet + sponsor + aff
- [x] Live-ports harbor, fuel dock, and haul-out directory — Petersburg, Dutch Harbor/Unalaska, Kodiak · [pages/alaska-harbor-fuel-haulout.html](pages/alaska-harbor-fuel-haulout.html) · shipped 2026-11-07 (Gustavus section added 2026-11-25, Hoonah section added 2026-11-24, Pelican section added 2026-11-23, Elfin Cove section added 2026-11-22, Craig section added 2026-11-21, Haines section added 2026-11-20, Skagway section added 2026-11-19, Yakutat section added 2026-11-18, Homer section added 2026-11-08, Valdez 2026-11-09, Whittier 2026-11-10, Kenai 2026-11-11, Cordova 2026-11-12, Juneau 2026-11-13, Ketchikan 2026-11-14, Sitka 2026-11-15, Wrangell 2026-11-16)
- [x] Homer, AK tides — NOAA `9455558` (Coal Point, Kachemak Bay) · NWS PKZ741/PKZ742 · NDBC HMSA2/46108/FILA2 · harbor, seafood & shore directory · [pages/homer-tides.html](pages/homer-tides.html) · shipped 2026-11-08 · sponsor + aff
- [x] Valdez, AK tides — NOAA `9454240` (Port Valdez) · NWS PKZ720/721/722 · NDBC VDZA2/46060/46061 · harbor, seafood & shore directory · [pages/valdez-tides.html](pages/valdez-tides.html) · shipped 2026-11-09 · fleet + sponsor + aff
- [x] Whittier, AK tides — NOAA `9454949` (Passage Canal) · NWS PKZ723/724/726 · NDBC WIXA2/PPXA2/46081 · tunnel-timing + harbor links, harbor, seafood & shore directory · [pages/whittier-tides.html](pages/whittier-tides.html) · shipped 2026-11-10 · sponsor + aff
- [x] Kenai, AK tides — NOAA `9455742` (Kenai City Pier, subordinate to Seldovia 9455500) · NWS PKZ740/PKZ742 · NDBC KNXA2/NKTA2/46108 · City Dock low-tide launch notes + city dock/dipnet cams, harbor, seafood & shore directory · [pages/kenai-tides.html](pages/kenai-tides.html) · shipped 2026-11-11 · sponsor + aff
- [x] Cordova, AK tides — NOAA `9454050` (Orca Inlet) · NWS PKZ725/PKZ710 · NDBC CRVA2/46060/46061 · tidal-grid + 150-ton travel-lift notes, FAA PACV cams, harbor, 7 seafood processors & shore directory · [pages/cordova-tides.html](pages/cordova-tides.html) · shipped 2026-11-12 · sponsor + aff
- [x] Juneau, AK tides — NOAA `9452210` (Gastineau Channel) · NWS PKZ031/PKZ013 · NDBC JNEA2/PTLA2/SCXA2 · Juneau-Douglas bridge clearance + Harris grid + ABLF notes, FAA Tram/Douglas/Lena Point/PAJN cams, CBJ harbors, 7 seafood processors & shore directory · [pages/juneau-tides.html](pages/juneau-tides.html) · shipped 2026-11-13 · sponsor + aff
- [x] Ketchikan, AK tides — NOAA `9450460` (Tongass Narrows) · NWS PKZ036/PKZ641 · NDBC KECA2/GIXA2/MRYA2 · Tongass Narrows 7-knot rule (33 CFR 162.240) + Thomas Basin/Bar Harbor grid notes + U.S. Customs arrival note, FAA PAKT/Point Higgins/Clover Pass/Twin Island cams, City of Ketchikan harbors, 7 seafood processors & shore directory (99 rows) · [pages/ketchikan-tides.html](pages/ketchikan-tides.html) · shipped 2026-11-14 · sponsor + aff
- [x] Sitka, AK tides — NOAA `9451600` (Sitka Sound) · NWS PKZ642/PKZ643 · NDBC ITKA2/SHXA2/46084 · outer-coast weather + five city harbors + GPIP 150-ton haul-out (Highmark) notes, FAA PASI + EarthCam/Sitka.com Crescent Harbor cams, 8 seafood processors & shore directory (84 rows) · [pages/sitka-tides.html](pages/sitka-tides.html) · shipped 2026-11-15 · sponsor + aff
- [x] Wrangell, AK tides — NOAA `9451204` (Wrangell Island) · NWS PKZ036/PKZ035 · NDBC WGXA2/SPXA2/CDEA2 · 23.3 ft Nov 25 swing + Shakes Island/Shoemaker grids + Marine Service Center 150-ton Travelift/300-ton ASCOM lift + weekday-only Petro Marine fuel dock notes, FAA PAWG + Level Island cams, Wrangell Ports & Harbors basins, 4 seafood processors & shore directory (80 rows) · [pages/wrangell-tides.html](pages/wrangell-tides.html) · shipped 2026-11-16 · sponsor + aff
- [x] Prince William Sound ports overview (#93) — NOAA `9454949`/`9454240`/`9454050`/`9454374`/`9454764` side by side · NWS PKZ720–726 + PKZ711/PKZ710 · NDBC WIXA2/PPXA2/46081/VDZA2/46060/46061/CRVA2 · port comparison table (stations, zones, harbormasters/VHF, fuel, haul-out, access) · 64-row Sound marine directory incl. 12 seafood processors · [pages/prince-william-sound-tides.html](pages/prince-william-sound-tides.html) · built by `tools/build_pws_overview.py` (called from refresh_live_pages.py) · shipped 2026-11-17 · fleet + sponsor + aff
- [x] Yakutat, AK tides — NOAA `9453220` (Yakutat Bay) · NWS PKZ053 Yakutat Bay + PKZ651 Cape Fairweather to Icy Cape + PKZ652 Icy Cape to Cape Suckling · NDBC YATA2/46083/46082 · outside-coast weather + 15.3 ft Nov 25 swing + winter grid-tide (no travelift) + Delta Western weekday fuel notes, FAA PAYA + Cape Yakataga cams, City & Borough harbor, 6 seafood processors (E&E/Yakutat Seafoods, Mystic Salmon, Alsek Fish, Kohne Family, Coffee Point, Maclay/Dry Bay) & shore directory (43 rows) · [pages/yakutat-tides.html](pages/yakutat-tides.html) · shipped 2026-11-18 · sponsor + aff
- [x] Skagway, AK tides (#53) — NOAA `9452400` (Taiya Inlet) · NWS PKZ012 Northern Lynn Canal (api.weather.gov lookup at station + harbor) + PKZ013 Southern Lynn Canal · NDBC SKTA2/SKXA2/SKDA2 + HAXA2 Haines · 24.5 ft Nov 25 drop (20.2 → −4.3 ft) + no-travelift trailer haul-out (20 t/40 ft)/tidal grid/Marine Maintenance Facility + Petro Marine east-side fuel dock + Lynn Canal north-wind notes, FAA PAGY (site 125) + Eldred Rock (248) + Haines (419) cams, Municipality of Skagway harbor/port, 0 seafood processors (none on ADF&G 2026 or NOAA 2025 lists for Skagway; nearest Haines Packing) & shore directory (41 rows, Skagway Chamber members-by-type) · [pages/skagway-tides.html](pages/skagway-tides.html) · shipped 2026-11-19 · sponsor + aff
- [x] Haines, AK tides (#37) — NOAA `9452435` (Haines Inlet; subordinate to Juneau 9452210, highs −9 min/+0.5 ft, lows −6 min) · NWS PKZ012 Northern Lynn Canal (api.weather.gov lookup at station + harbor) + PKZ013 Southern Lynn Canal · NDBC HAXA2 Haines Harbor/ERXA2 Eldred Rock/SKXA2 Skagway Harbor (all fresh) · 24.3 ft Nov 25 drop (20.4 → −3.9 ft) + no-travelift 92×16 ft Portage Cove grid + weekday 1–4 PM Borough fuel dock + Delta Western upland fuel + Letnikof/Lutak seasonal + two-days-underway rule notes, FAA Haines (419) + Eldred Rock (248) + Skagway (125) cams, Haines Borough Ports & Harbors, 2 seafood processors (Haines Packing Co. ADF&G F6506 + NOAA FPP; DeJon Delights NOAA FPP) & shore directory (46 rows, Haines Chamber members) · [pages/haines-tides.html](pages/haines-tides.html) · shipped 2026-11-20 · sponsor + aff
- [x] Craig, AK tides (#33) — NOAA `9450551` (Craig, Klawock Inlet; harmonic station) · NWS PKZ641 Dixon Entrance to Cape Decision out to 15 NM (api.weather.gov returns no zone at the town point; every water point off the harbor and out through San Alberto/Bucareli bays returns PKZ641) + PKZ036 Clarence Strait (Hollis/IFA side) · NDBC CRGA2 Craig/46145 Central Dixon Entrance (ECCC)/CDEA2 Cape Decision (all fresh) · 15.0 ft Nov 25 drop (12.3 → −2.7 ft) + three tidal grids ($1/ft/day) + City Brownell hydraulic-trailer haul-out (~52 ft/50 t) + Petro Marine winter Mon–Sat fuel dock + outside-coast gale notes, FAA Craig cam (site 159), City of Craig harbors (North Cove/South Cove/City Float/False Island), 10 seafood processors (ADF&G 2026 Craig: EC Phillips Craig plant, Silver Bay Craig, Noyes Island Smokehouse, Seaborn, Hollis Bay, Snow Pass; Klawock: The Chop Shop, Wildfish Cannery; Chamber: Spirit Bear, Seagrove Kelp) & shore directory (60 rows, POW Chamber local-business directory) · [pages/craig-tides.html](pages/craig-tides.html) · shipped 2026-11-21 · sponsor + aff
- [x] Elfin Cove, AK tides (#35) — NOAA `9452634` (Elfin Cove, Port Althorp; harmonic reference station) · NWS PKZ022 Cross Sound + PKZ643 Cape Edgecumbe to Cape Spencer out to 15 NM + PKZ021 Icy Strait (api.weather.gov point lookups) · NDBC ELFA2/GEXA2/CSXA2/46083 · 16.5 ft Nov 25 tide drop (13.9 → −2.7 ft; 16.8 ft Dec 24) + shallow Gunk Hole entrance (~5 ft controlling depth per guides) + two tidal grids (lower to ~60 ft, no travelift) + seasonal fuel float + Cross Sound SCA callout, FAA Cape Spencer (267) + Pelican (172, in maintenance) + Gustavus Dock (232) cams, 3 seafood processors (Elfin Cove Fish Co. F13351; Pelican: Highliner Lodge Fish House F14681, Yakobi Fisheries F10294) & lodge/shore directory (28 rows) · [pages/elfin-cove-tides.html](pages/elfin-cove-tides.html) · shipped 2026-11-22 · sponsor + aff
- [x] Pelican, AK tides (#48) — NOAA `9452611` (Pelican Harbor, Lisianski Inlet; harmonic reference station per MDAPI tidePredOffsets type R, chart 17303) · NWS PKZ022 Cross Sound (api.weather.gov at the station, harbor and inlet points) + PKZ643 Cape Edgecumbe to Cape Spencer out to 15 NM (west of Lisianski Strait) · NDBC PEXA2/GEXA2/CSXA2/46083 · 15.9 ft Nov 25 tide drop (12.8 → −3.0 ft; 16.1 ft Dec 24) + four tidal grids with City Code 14.08.180 36-hour/attended rule (no travelift) + Pelican Fuels Mon/Wed/Fri 9–12 & 1–4, Sat 9–12 (closed Thanksgiving Nov 26–27) + Cross Sound SCA / FAA strong NW & SE winds callout, FAA Pelican (172, still in maintenance) + Cape Spencer (267) cams, 3 seafood processors (Yakobi Fisheries F10294; Highliner Lodge Fish House F14681 / Indigo Fisheries; Elfin Cove Fish Co. F13351 ~15 NM north) & lodge/shore directory (28 rows) · [pages/pelican-tides.html](pages/pelican-tides.html) · shipped 2026-11-23 · sponsor + aff
- [x] Hoonah, AK tides (#39) — NOAA `9452438` (Hoonah, Port Fredrick; harmonic reference station per MDAPI tidePredOffsets type R; harmonics from a short 2009-10-31 → 2009-12-06 gauge; chart 17302) · NWS PKZ021 Icy Strait (api.weather.gov at the station/Port Frederick mouth) + PKZ032 Northern Chatham Strait (east of Point Adolphus) · NDBC RIXA2 Rocky Island/GUXA2 Gustavus Dock/NKXA2 Naked Island (all fresh) · 22.2 ft Nov 25 tide drop (18.1 → −4.1 ft; 22.2 ft Dec 24) + HMIC 220-ton Travelift 2026 rates + two harbors (George Hall inner ~230 berths / City Dock outer) + Hoonah Fuel VHF 11 + Cross Sound/Southern Lynn Canal SCA callout, FAA Hoonah (418, four cams all fresh) + Gustavus Dock (232) cams, 1 licensed seafood processor (Hoonah Cold Storage F9173 / FPP 32927) + 1 small smoked-fish shop (Smokey's) & charter/shore directory (33 rows) · [pages/hoonah-tides.html](pages/hoonah-tides.html) · shipped 2026-11-24 · sponsor + aff
- [x] Gustavus, AK tides (#36) — NOAA `9452534` (Bartlett Cove, Glacier Bay; harmonic reference station per MDAPI tidePredOffsets type R; established 1979-08-21; ~5 NM NW of the Gustavus Dock; charts 17318/17302) · NWS PKZ011 Glacier Bay (api.weather.gov at Bartlett Cove/NW of Point Gustavus) + PKZ021 Icy Strait (Gustavus Dock/Icy Passage) · NDBC GUXA2 Gustavus Dock/RIXA2 Rocky Island/CSXA2 Cape Spencer (BLTA2 Bartlett Cove has no realtime file) · 21.4 ft Thanksgiving tide drop (18.1 → −3.3 ft Nov 26; 22.1 ft Dec 24) + loading-only city floats at the State Dock (2-hr limit) + tidal Salmon River ramp, no travelift (nearest Hoonah HMIC) + Gustavus Dray dock fuel 5–9 AM Mon–Sat summer / on-call winter + Bartlett Cove seasonal fuel dock + Glacier Bay KWM20/permit rules · FAA WeatherCams Gustavus Dock (232, all 4 cams current) + Gustavus (434, cam 1 in maintenance since Oct 25) · 42-row directory incl. Gustavus Packing Co. (ADF&G F14938) · original Gustavus SVGs (Icy Passage mast, vintage fuel-pump tide marker, beach strawberry) + PD 1899 Curtis/Harriman and PD NPS aerial photos · [pages/gustavus-tides.html](pages/gustavus-tides.html) · shipped 2026-11-25 · sponsor + aff
- [x] Tenakee Springs, AK tides (#54) — NOAA `9452386` (Tenakee; harmonic reference station per MDAPI tidePredOffsets type R; at the town waterfront) · NWS PKZ032 Northern Chatham Strait (api.weather.gov point lookups in the harbor, waterfront and all of Tenakee Inlet; the town point itself returns land zone AKZ321) + PKZ033 Southern Chatham Strait (run south to Peril Strait/Angoon) · NDBC TKEA2 Tenakee Springs/PCXA2 Point Craven/RIXA2 Rocky Island (all fresh) · 20.4 ft Nov 27 drop (17.8 → −2.6 ft; 22.5 ft Dec 24) + D Float first-come transient ($0.80/ft/day, $5/ft/mo, 30 A $20/day, self-pay) + city fuel dock winter Sat/Mon/Wed 10–2 only (closed Fri Nov 27) + no landfill/pack-it-out + no clinic/haul-out (nearest Hoonah) notes, FAA Tenakee Springs (site 166, all four cams live) + Hoonah (418) + Angoon (251) cams, City of Tenakee Springs harbor/fuel, 0 seafood processors in town (none on ADF&G 2026; nearest Hoonah Cold Storage listed) & shore directory (24 rows; tenakeespringsak.com business association/lodging, city pages, USPS, Alaska Seaplanes, Ward Air, AMHS), original Tenakee SVGs (inlet mast, steaming tub, Dungeness crab) + PD 1901 Blankenburg main-street photo + CC BY-SA 4.0 Gillfoto 2016 ferry/floatplane dock photo · [pages/tenakee-springs-tides.html](pages/tenakee-springs-tides.html) · shipped 2026-11-26 · sponsor + aff
- [x] Angoon, AK tides (#28) — NOAA `9451895` (Killisnoo; subordinate to Juneau 9452210: highs −6 min/−2.1 ft, lows −4 min/0.0 ft; ~2 NM S of town) + NOAA current station `PCT4106` Turn Point, Kootznahoo Inlet (subordinate to SEA0103; new 8-day slack/max table refreshed nightly via `CURRENTS` in refresh_live_pages.py) · NWS PKZ032 Northern Chatham Strait (api.weather.gov at the waterfront, Turn Point, Killisnoo and Chatham Strait south to ~57.1 N; town point returns land zone AKZ324) + PKZ033 Southern Chatham Strait (from ~57.0 N) · NDBC PCXA2 Point Craven/PGXA2 Point Gardner/TKEA2 Tenakee Springs (all fresh) · Turn Point currents to 8.9 kt Nov 28 (10.0-kt ebb Dec 25) + 17.3 ft Nov 28 drop (15.7 → −1.7 ft; 22.0 ft Dec 24) + city transient moorage $0.50/ft/day (2024 rate sheet) + Angoon Oil & Gas fuel float + 16×72 ft tidal grid/no travelift (nearest Sitka GPIP/Hoonah HMIC) + dry community (AMCO: sale & importation banned since 2013) notes, FAA Angoon (PAGN, site 251) + Kootzcam Angoon (Kootznoowoo, link only) + Tenakee cams, City of Angoon harbor, 0 seafood processors in town (none on ADF&G 2026; nearest Sitka Sound Seafoods/SPC/Silver Bay Sitka + Hoonah Cold Storage listed) & shore directory (21 rows), original Angoon SVGs (Kootznahoo mast, Turn Point rip arrows, brown bear) + PD c.1900 Soboleff waterfront + CC BY 2.0 James Brooks 2014 photos · [pages/angoon-tides.html](pages/angoon-tides.html) · shipped 2026-11-27 · sponsor + aff
- [x] Icy Strait, Cross Sound & Chatham Strait overview — six NOAA tide stations side by side (`9452634` Elfin Cove, `9452611` Pelican, `9452534` Bartlett Cove/Gustavus, `9452438` Hoonah, `9452386` Tenakee Springs, `9451895` Killisnoo/Angoon) + 8-day slack/max current tables for `PCT4361` North Inian Pass (middle), `SEA0830` South Inian Pass (west end), `SEA1003` Glacier Bay entrance (midchannel) and `PCT4106` Turn Point · NWS PKZ643/PKZ022/PKZ021/PKZ011/PKZ032/PKZ033 · NDBC CSXA2/GEXA2/PEXA2/GUXA2/RIXA2/NKXA2/TKEA2/PCXA2/PGXA2/46083 (all fresh at build) · port comparison table + winter fuel-dock schedule table (Pelican Mon/Wed/Fri/Sat, Tenakee Sat/Mon/Wed 10–2, Gustavus on call, Elfin Cove/Angoon no posted hours) · FAA Cape Spencer/Gustavus Dock/Hoonah/Tenakee/Angoon cams + Kootzcam (Pelican site 172 not linked: last image 2026-09-09) · 114-row regional directory (six towns, located-in-town rows only, de-duplicated; 6 seafood processors) · original SVGs (chart-style mast, Inian Pass rip icon, humpback fluke) + PD 1917 Winter & Pond Al-Ki wreck / CC BY-SA 2.0 Chatham Strait crossing photos · [pages/icy-strait-chatham-tides.html](pages/icy-strait-chatham-tides.html) · built by `tools/build_icy_chatham_overview.py` (called from refresh_live_pages.py) · shipped 2026-11-28 · fleet + sponsor + aff
- [x] Kake, AK tides (#42) — NOAA `9451528` (Kake Harbor, Keku Strait; harmonic reference station per MDAPI tidePredOffsets type R; at the harbor south of downtown) + NOAA current station `PCT3711` Devils Elbow, Rocky Pass (subordinate to SEA0103 Wrangell Narrows, ×0.8; new 8-day slack/max table refreshed nightly via `CURRENTS`; `SEA0505` Kake Harbor current skipped — peaks only ~0.2 kt) · NWS PKZ034 Frederick Sound (api.weather.gov at the harbor, waterfront and Keku Strait off town; town point returns land zone AKZ327) + PKZ035 Sumner Strait (south Keku Strait/Rocky Pass) + PKZ033 Southern Chatham Strait · NDBC FFIA2 Five Fingers/PGXA2 Point Gardner/CDEA2 Cape Decision (all fresh; no active NDBC station in Kake) · 16.3 ft Dec 7 drop (14.9 → −1.4 ft; 21.2 ft Dec 24) + Rocky Pass slack-water callout (3.6 kt flood Dec 25) + $0.70/ft transient + call-ahead OVK fuel dock + Kake Tribal Fuel road station + no travelift (Wrangell MSC/Sitka nearest) + AML Monday-noon barge cutoff, FAA Kake (site 4) + Petersburg (186) + Angoon (251) cams, seven news links, 22-row directory incl. 4 seafood processors (nearest ADF&G-registered plants, all in Petersburg; none in Kake on the 2026 map), original Kake SVGs + PD c.1905 UW totems / CC BY-SA 2010 cannery photos; excluded cityofkake.com (out-of-date lookalike of cityofkake.org), visitkake.com and waterfrontlodgekake.com (did not load) · [pages/kake-tides.html](pages/kake-tides.html) · shipped 2026-11-29 · sponsor + aff
- [x] Port Alexander, AK tides (#50) — NOAA `9451054` (Port Alexander, Baranof Island; harmonic reference station per MDAPI tidePredOffsets type R; SHEF PLXA2, in the harbor) + NOAA current station `PCT4061` Cape Ommaney Light, 5 mi E of (subordinate to SEA0103, flood ×0.3/ebb ×0.5, flood 005°/ebb 185°; new 8-day slack/max table refreshed nightly via `CURRENTS`; peaks only ~1–1.7 kt) · NWS PKZ033 Southern Chatham Strait (api.weather.gov at the harbor and east of town; town point returns land zone AKZ327) + PKZ642 Cape Decision to Cape Edgecumbe out to 15 NM (south/west toward Cape Ommaney; Small Craft Advisory active at fetch) · NDBC PLXA2 Port Alexander/CDEA2 Cape Decision/46084 Cape Edgecumbe (all fresh) · entrance callout (Coast Pilot 8: 150-ft federal channel, 10-ft controlling depth 2011, lighted 334° range, submerged pipeline no-anchor zone, inner channel unmaintained, 3-mph limit) + 412-ft/250-ft state floats + 48-ft grid (≤60 t; no travelift) + summer-only limited fuel at the general store (fuel up in Sitka) + 16.7-ft Christmas Eve drop (13.8 → −2.8 ft) + PKZ033 "near ocean entrances" note, FAA Port Alexander (site 182, all 4 cams fresh) + Sitka (253) + Kake (4) cams, six news links, 19-row directory incl. 5 seafood processors (nearest Sitka plants; no Port Alexander plant on the NOAA 2025 FPP list), Laughing Raven Lodge, Fishermen's Inn, Baranautica Air Service (Mon/Fri Sitka EAS), seaplane base, USPS; original SVGs (entrance mast, diamond daymark + 334° range, hand troller) + PD c.1920 NARA troll-fleet / PD NOAA aerial photos; not listed: general store and summer buying scow (no current public name/contact) · [pages/port-alexander-tides.html](pages/port-alexander-tides.html) · shipped 2026-11-30 · sponsor + aff
- [x] Baranof Warm Springs, AK tides (#30) — NOAA `9451625` (Baranof, Warm Spring Bay; harmonic reference station per MDAPI tidePredOffsets type R) + NOAA current station `PCT4081` Point Gardner Light, 2 mi W of (subordinate to SEA0103, flood ×0.6/ebb ×1.0, flood 350°/ebb 170°; new 8-day slack/max table refreshed nightly via `CURRENTS`; Dec max 3.5-kt ebb Christmas Day 5:37 PM) · NWS PKZ032 Northern Chatham Strait (api.weather.gov now returns PKZ032 at the bay point and every water point off the mouth) + PKZ033 Southern Chatham Strait (from ~57.00 N toward Point Gardner); no alerts at fetch · NDBC PGXA2 Point Gardner/PCXA2 Point Craven/ITKA2 Sitka (all fresh) · callout: Coast Pilot 8 entrance (Warm Spring Bay Light 27 ft diamond daymark, 6¼-fm shoal 230 yd E of light, north-shore reef E of village, south-shore bights, cascade current sets out), CBS dock (250-ft float, seaplane float, water, 40-ft grid, iron-ranger fees per CBS Res. 2017-07: $10–$40/day by length, confirm current rate), no fuel/store/clinic (nearest Angoon ~25 NM), 20.3-ft Christmas Eve drop (16.5 → −3.8 ft), CBS draft 2027 CRLUP hot-springs limits (6 clients + guide, 18 groups/week peak season; 13,000 users, commercial visitors 361 → 1,753 2023–2026) · no FAA cam within ~17 NM: linked Sitka (253), Angoon (251, east cam in maintenance), Kake (4) · five news links · 25-row directory incl. 8 seafood processors (5 nearest-by-air Sitka + 3 nearest-by-boat Petersburg; none in BWS), Baranof Wilderness Lodge, USFS Baranof Lake Cabin, public bathhouse, BNF float, Harbor Air Services + Baranautica (both list BWS), Angoon fuel/store/clinic labeled nearest · original SVGs (falls masthead, three-tub bathhouse, purse seiner) + PD c.1905 Grohman falls / free-use 2005 falls / CC BY-SA seiners-at-float photos; not listed: summer tenders/buying scows (no public name/contact) · [pages/baranof-warm-springs-tides.html](pages/baranof-warm-springs-tides.html) · shipped 2026-12-01 · sponsor + aff
- [x] Craig directory deepened (+5 rows: Haida Wild Alaska Seafoods, Haida Charters, Cedar Bough Ecotours, SEARHC Alma Cook clinic, Hydaburg Seaplane Base; 77 → 82) · 2026-12-05
- [x] Craig directory deepened (+5 rows: Dreamcatcher Bed & Breakfast from the POW Chamber local-business directory + its own site; Craig and Klawock post offices from the USPS locator; Craig Seaplane Base (CGA) and Klawock Airport (AKW) from FAA NFDC; 60 → 65). First Craig deepening since the 2026-11-21 ship. Not added: Trojan & Son LLC (trojanandson.com loads a blank page), Southeast Alaska Getaway (Facebook-only) · 2026-11-30
- [x] Hoonah directory deepened (+5 rows: Alaska Marine Lines Hoonah Service Center from lynden.com; Icy Strait Lumber Mill, Harbor Marine LLC, Catch of the Day whale watching and Oso Gordito food truck from the City of Hoonah local business directory; 33 → 38). First Hoonah deepening since the 2026-11-24 ship · 2026-11-29
- [x] Wrangell directory deepened (+6 rows: Muddy Water Adventures water taxi/landing-craft freight and Summit Charters jet-boat charters from their own sites; Oceanside B&B, Forget Me Not Lodging, Chrome Chasers Lodge and Northwest Marine Surveyor from the City of Wrangell organization directory; 80 → 86). First Wrangell deepening since ship. Excluded: Delta Western Wrangell (city listing, but not on deltawestern.com site list), Wrangell Hostel (closed until further notice), nightngalecharters.com and alaskacic.com (502), seakflyfishing.com (404), fishwrangell.com, islandcottage.org, mtdewey111.com (no connection) · 2026-12-01
- [x] Petersburg directory deepened (+6 rows: first seafood processors on the page — Silver Bay Seafoods Petersburg F14943, Tonka Seafoods F9982, Coastal Cold Storage F2756 (+ its seasonal restaurant), Northern Lights Smokeries F7120 — from the ADF&G 2026 SE processor map and company sites; AMHS Petersburg terminal; 43 → 49). Not added: ADF&G-listed 'Craig Fisheries - Petersburg Fisheries F14467' (no separate public contact; plant now run as Silver Bay Petersburg) and Aquatech Seafood F9984 (Anchorage-based exporter, no Petersburg address found). nlsmokeries.com is http-only (no TLS) · 2026-11-28
- [x] Haines directory deepened (+5 rows: AMHS Haines Ferry Terminal, Haines Skagway Fast Ferry, Chilkoot Haven lodging, Cozy Cove Cottage, Deer Heart Restaurant — AMHS community page, company sites and the Haines Chamber member directory; 46 → 51). moosehornllc.com (Moosehorn Laundry & Coffee) did not load, so that business was left out · 2026-11-26
- [x] Yakutat directory deepened (+5 rows: Alaska Marine Lines Yakutat Service Center, Alaska Air Cargo YAK, FAA Yakutat Airport record, Icy Waves Surf Shop, Mallott's OTC medications; 43 → 48). icywaves.com did not load (listed without website) · 2026-11-25
- [x] Skagway directory deepened (+4 rows: Haines Skagway Fast Ferry, The Historic Skagway Inn, Mile Zero B&B, Sgt. Preston's Lodge; 41 → 45) · 2026-11-23
- [x] Juneau directory deepened (+7 rows: six Auke Bay/Juneau fishing charters — Juneau Whale & Rod, Juneau Sportfishing, Big Jim's, Juneau Charters, 49th Fathom, Adventures in Alaska — and Safeway Juneau, each from the company's own site; 78 → 85; Juneau previously had no charter listings) · 2026-11-22
- [x] Ketchikan directory deepened (+4 rows: Southeast Marine Surveyors, Southeast Stevedoring Corp from the POW Chamber list; Heen Kahidi Dining Room and 108 Tap House from Visit Ketchikan's restaurant page; 99 → 103). gilmorehotel.com excluded (hacked/spam-injected page) · 2026-11-21
- [x] Kenai directory deepened (+13 restaurant rows from the City of Kenai's official ilovekenai.com dining guide; 40 → 53) · 2026-11-20
- [x] Whittier directory deepened (+6 rows: Phillips Cruises, Discovery Voyages, Alaska Wild Guides, Alaska Sea Kayakers, Paddlers' Realm from Greater Whittier Chamber lists; Polar Marine Alaska mobile electronics) · 2026-11-19
- [x] Petersburg directory deepened (+11 rows: marine/auto parts, outfitter, pharmacy, liquor, rentals/RV park, glacier-tour boat, ferry/air ticketing, airport parking — Petersburg Chamber member directory + Rexall site; Petersburg processors still held with the five-port pack) · 2026-11-18
- [x] Homer directory deepened (+28 rows from the Homer Marine Trades Association member directory: repair, fiberglass, refrigeration, props, welding, ROV/diving, chandlery, haul-out/storage, water taxi/freight, 1 seafood processor) · 2026-11-17
- [x] Kodiak directory deepened (+17 non-processor rows from the Kodiak Chamber member directory: air/floatplane, ferry, freight, clinics, groceries, restaurants, charter; Kodiak processors still held with the five-port pack) · 2026-11-16
- [x] Valdez directory deepened (+14 rows from the Valdez 2026 visitor guide business directory) · 2026-11-15
- [x] Unalaska + Dutch Harbor directories deepened from the City of Unalaska business directory (+35 rows each; seafood processors still held with the five-port pack) · 2026-11-14
- [x] Prince of Wales Island overview — nine NOAA tide stations side by side (`9450364` Hydaburg, `9450551` Craig, `9450618` Shinaku Inlet/Klawock, `9450817` Tuxekan/Naukati, `9451095` Port Protection/Point Baker, `9450906` Beck Island/Coffman Cove, `9450625` Lindeman Cove/Thorne Bay, `9450581` Kasaan, `9450544` Hollis) + slack/max current tables for `PCT3256` Sukkwan Narrows, `SEA0901` Klawock Narrows, `PCT3456` Tuxekan Passage, `SEA0604` Helm Rock (Sumner Strait; `SEA0606` Port Protection is "weak and variable"), `PCT3036` Lincoln Rock, `PCT3026` Narrow Point · NWS PKZ641/PKZ036/PKZ035 · NDBC CRGA2/46145/46205/SPXA2/CDEA2 · port comparison + who-sells-fuel table · FAA Craig/Klawock/Hydaburg/Thorne Bay/Whale Pass/Edna Bay cams (Kasaan 187 + Coffman Cove 247 stale since Oct 2026, unlinked) · 81-row island directory (10 seafood processors) from port_slug craig + new prince-of-wales · [pages/prince-of-wales-island-tides.html](pages/prince-of-wales-island-tides.html) · built by `tools/build_pow_overview.py` (called from refresh_live_pages.py) · shipped 2026-12-02 · fleet + sponsor + aff
- [x] Point Baker & Port Protection, AK tides — NOAA `9451095` (Port Protection, subordinate to Sitka 9451600) + Helm Rock current table `SEA0604` bin 12 (nightly via CURRENTS; refresh_live_pages.currents() now takes an optional NOAA bin) · NWS PKZ035/PKZ036 · NDBC CDEA2/WGXA2 · FAA Level Island 3/Whale Pass 1113/Edna Bay 226/Petersburg 186 cams (Wrangell 73 in maintenance, not linked) · 36-row directory (8 nearest seafood processors: 4 Petersburg, 4 Wrangell; none local) · Coast Pilot ch.7 entrance/Helm Rock/traffic-lane notes, Nov 2026 floating-cafe sinking + seasonal-fuel warning, 17.7-ft Christmas Eve drop · PD 1915 USDA Sumner Strait kelp photo + CC BY-SA 4.0 satellite view, original SVGs · [pages/point-baker-port-protection-tides.html](pages/point-baker-port-protection-tides.html) · shipped 2026-12-03 · sponsor + aff (pointbaker.com is for sale — excluded)
- [x] Cordova directory deepened (+4 rows: North Pacific Marine Surveys, Alaska Marine Response salvage/towing, Dutch Marine Industries, Lost Coast Engineering marine electrical; 55 → 59). cordovarose.com excluded (gambling spam) · 2026-12-03
- [x] Thorne Bay, AK tides — NOAA `9450625` (Lindeman Cove, harmonic reference station at the bay mouth, ~5 NM S of town) + Narrow Point current table `PCT3026` (nightly via CURRENTS) · NWS PKZ036/PKZ035 (Gale Warning PKZ036, SCA PKZ035 and POW Wind Advisory at fetch) · NDBC SPXA2/GIXA2/CRGA2 · FAA Thorne Bay (1110), Harris River Pass (250), Whale Pass (1113), Klawock (25) cams (Kasaan 187 + Coffman Cove 247 still stale, unlinked) · 7 news links · 43-row directory (9 nearest seafood processors: none in Thorne Bay per NOAA AFSC) · entrance kelp shoal/rips + floating logs (Coast Pilot 8 ch.5 ¶349–352), two city harbors, KTB seaplane base (no fuel, sea otters on ramp), 23.6-ft Christmas Eve drop · original log-camp SVGs + PD 1899 Moser saltery / PD 2024 USFS Sandy Beach photos · [pages/thorne-bay-tides.html](pages/thorne-bay-tides.html) · shipped 2026-12-04 · sponsor + aff
- [x] Hydaburg, AK tides — NOAA `9450364` (Hydaburg, Sukkwan Strait) + Sukkwan Narrows current table `PCT3256` · NWS PKZ641/PKZ036 · NDBC CRGA2/46145/46205 · FAA Hydaburg 104, Harris River Pass 250, Craig 159, Klawock 25 cams · 7 news links · 35-row directory (11 seafood processors: 1 local Haida Wild Alaska Seafoods + 10 nearest in Craig/Klawock/Hollis/Ketchikan) · [pages/hydaburg-tides.html](pages/hydaburg-tides.html) · PD c1915 Thwaites + CC BY-SA 2011 totem-park photos + 3 original SVGs · shipped 2026-12-05 · sponsor + aff
- [x] Gustavus directory deepened (+5 rows: The Halibut House from the Gustavus Packing Co. lodging page; Nagoonberry Cabins, Glacier Bay Getaway Cabins, Glacier Bay Domes and Gustavus Taxi from Gustavus Visitors Association member listings; 42 → 47). First Gustavus deepening since the 2026-11-25 ship. Excluded: fishalaskacharters.com and glacierbayfishing.com (now casino spam), gustavusalaskafishing.com (HTTP 500), glacierbaygetawaycabins.com (placeholder page; listed without website) · 2026-12-04
- [x] Coffman Cove, AK tides — NOAA `9450906` (Beck Island, Clarence Strait; subordinate to Ketchikan 9450460, HW +10 min ×1.05) + Lincoln Rock current table `PCT3036` (nightly via CURRENTS; Dec peak 2.4-kt ebb Christmas Day) · NWS PKZ036/PKZ035 (Gale Warning PKZ036, SCA PKZ035, POW Wind Advisory at fetch) · NDBC SPXA2/WGXA2/CDEA2 · FAA Whale Pass 1113, Thorne Bay 1110, Klawock 25, Level Island 3 cams (Coffman Cove 247 in maintenance, last image 2026-10-08 — not linked) · 7 news links · 46-row directory (10 seafood processors: 1 local Snow Pass Seafoods + 4 Wrangell, 2 Craig, 1 Klawock, 2 Petersburg) · Coast Pilot 8 ch.5 ¶419–425 entrance rocks, R&R Fuel (gas/diesel/propane, call first; Coast Pilot 'emergency only' line dated), no verified clinic since SEARHC left in 2023, 23.9-ft Christmas Eve drop (20.0 → −3.9 ft; Craig 15.2) · PD 2006 USFS archaeology-dig + PD 2019 waterfront-pavilion photos + 3 original SVGs · [pages/coffman-cove-tides.html](pages/coffman-cove-tides.html) · shipped 2026-12-06 · sponsor + aff
- [x] Thorne Bay directory deepened (+4 rows: Seaborn Seafood LLC and Noyes Island Smokehouse, Craig, from the NOAA Dec 6 2026 federal plant list + ADF&G 2026 map; Alaska by Sea, LLC charter yacht and Island Air Express from POW Chamber listings; 43 → 47). First Thorne Bay deepening since the 2026-12-04 ship · 2026-12-06
- [x] Klawock, AK tides — NOAA `9450618` (Shinaku Inlet, harmonic reference station at the head of Klawock Inlet, ~3 NM NW of the city floats; GT 10.09 ft) + Klawock Narrows current table `SEA0901` bin 5 (nightly via CURRENTS; flood 100°/ebb 269°; Dec peak 1.2-kt ebb Christmas Eve) · NWS PKZ641/PKZ036 (SCA PKZ641, Gale Warning PKZ036, High Wind Watch AKZ328 at fetch) · NDBC CRGA2/46145/46205 (all fresh) · FAA Klawock 25, Craig VWOS 1151, Craig 159, Harris River Pass 250 cams (all fresh) · 7 news links · 54-row directory (9 seafood processors: 2 local — Wildfish Cannery, The Chop Shop — + 7 nearest in Craig/Hollis/Hydaburg) · 15.1-ft Christmas Eve drop vs 23.9 ft at Coffman Cove; winter harbor ice, no fuel dock (Coast Pilot: nearest Craig), 68-ft grid, Big Salt Lake reversing flow · [pages/klawock-tides.html](pages/klawock-tides.html) · PD c1908 Case & Draper + PD 2018 National Guard photos + 3 original SVGs · shipped 2026-12-07 · sponsor + aff
- [x] Angoon directory deepened (+4 rows: Angoon Seaplane Base AGN from FAA NFDC; Ward Air from its own site; Hanson Maritime Co. salvage/towing and SEARHC Mt. Edgecumbe Medical Center, Sitka, as nearest; 21 → 25). First Angoon deepening since the 2026-11-27 ship. Also corrected the Port Alexander Mt. Edgecumbe phone to 907-623-1800 (SEARHC page) · 2026-12-07
- [x] Hollis, AK tides — NOAA `9450544` (Hollis Anchorage, Kasaan Bay; harmonic reference station; GT 15.88 ft) + Happy Harbor, Kasaan Island current table `SEA0709` bin 14 (nightly via CURRENTS; flood 302°/ebb 118°; Dec peak 0.7-kt ebb Christmas Day) · NWS PKZ036 Clarence Strait (Gale Warning late tonight through Wednesday at fetch) · NDBC SPXA2/GIXA2/WGXA2 (all fresh) · FAA Harris River Pass 250, Twelve Mile Arm 1080, Thorne Bay VWOS 1110, Klawock 25 cams (all fresh; Kasaan 187 still in maintenance, unlinked) · 7 news links · 47-row directory (10 seafood processors: 1 local Hollis Bay Seafoods + 9 nearest in Craig/Klawock/Ketchikan) · Coast Pilot 8 ch. 5 ¶303–308 entrance reefs (gravel reef uncovering 9 ft, rock uncovering 3 ft), small-boat float + seaplane float + ramp, Clark Bay IFA terminal, no verified fuel dock/grid/haul-out, 23.5-ft Christmas Eve drop (19.6 → −3.8 ft; Craig 15.2) · PD 1957 USFS spar-tree photo + CC BY-SA 2.0 2007 IFA *Prince of Wales* ferry photo + 3 original SVGs · [pages/hollis-tides.html](pages/hollis-tides.html) · shipped 2026-12-08 · sponsor + aff
- [x] Whittier directory deepened (+4 rows from the Greater Whittier Chamber 2026 map/directory, each checked on its own site: Glacier Jetski Adventures, Lazy Otter Café & Gifts (summers only), Prince William Sound Salt Co (Lot 8 Harbor View Dr; runs the 360° harbor cam), Whittier Parking & Campground (boat-trailer parking + seasonal camping); 41 → 45). First Whittier deepening since 2026-11-19. Excluded: glacierjetskiadventures.com over http (HTTP 500; https works), whittierfudge.com (no response) · 2026-12-08
- [x] Naukati Bay, AK tides — NOAA `9450817` (Tuxekan, 0.5 mile south of; subordinate to Sitka 9451600: highs −17 min/+0.9 ft, lows −7 min/−0.1 ft) + Tuxekan Passage current table `PCT3456` (nightly via CURRENTS; flood 323°/ebb 137°; Dec peak 1.4-kt flood Christmas night, 0.7-kt ebb) · NWS PKZ641 Dixon Entrance to Cape Decision (town point returns land zone AKZ328; every Tuxekan Passage/Sea Otter Sound water point returns PKZ641; Small Craft Advisory through late Thursday, SE gales to 45 kt Sat–Sun at fetch) + PKZ035 Sumner Strait (northern approach via El Capitan Passage) · NDBC CRGA2/CDEA2/SPXA2 (all fresh) · FAA Whale Pass VWOS 1113, Edna Bay 226 (camera 2 out of order), Klawock 25, Craig VWOS 1151 cams (all fresh; Coffman Cove 247 still stale, unlinked; no cam in Naukati) · 7 news links · 41-row directory (9 seafood processors: 5 local Sea Otter Sound oyster farms — Tommaso Shellfish, Blue Starr Oyster Co., Alaska Gold Oysters, Adonai Seafood Delights, Shikat Bay Oyster — + 4 nearest in Craig/Klawock) · Coast Pilot 8 ch. 6 ¶552–571 rocky/kelp entrance + Klinau Island 5-ft rock + Village Rock, public dock (ramp, floatplane dock, finger slips, ~250 ft commercial moorage; harbor 907-629-4319), AK62 seaplane base, no verified fuel float (Naukati Connection store gas/diesel/propane), 16.2-ft Christmas Eve drop (13.5 → −2.7 ft; Coffman Cove 23.9, Craig 15.2), all December minus tides after dark · PD c.1908 Case Tuxekan village photo + PD 2022 USFS Naukati Spring photo + 3 original SVGs · [pages/naukati-bay-tides.html](pages/naukati-bay-tides.html) · shipped 2026-12-09 · sponsor + aff
- [x] Valdez directory deepened (+4 rows, each from City of Valdez pages: Valdez Small Boat Harbor tidal grid (to 120 ft / 250 GT) and Fishermen's Dock 8,500/14,000-lb hoists from the Boat Yard page; Stan Stephens Glacier & Wildlife Cruises (112 N Harbor Dr) and Nat Shack harbor food trailer from the 2026 Business Spotlight series; 48 → 52). First Valdez deepening since 2026-11-15. Excluded: stanstephenscruises.com link (did not load for us; listed without link) · 2026-12-09
- [x] Kasaan, AK tides — NOAA `9450581` (Kasaan Bay; harmonic reference station; GT 15.69 ft) + Happy Harbor, Kasaan Island current table `SEA0709` bin 14 (nightly via CURRENTS; flood 302°/ebb 118°; Dec peak 0.7-kt ebb Christmas Day, 0.6-kt flood) · NWS PKZ036 Clarence Strait (town point returns land zone AKZ328; all Kasaan Bay/entrance water points return PKZ036; no headlines at fetch; SE gales to 45 kt Sat and SE storm force to 50 kt Tue) · NDBC SPXA2/GIXA2/WGXA2 (all fresh) · FAA Harris River Pass 250, Thorne Bay VWOS 1110, Twelve Mile Arm 1080, Klawock 25 cams (all fresh; Kasaan 187 still in maintenance, last image Oct 28, unlinked) · 7 news links · 50-row directory (9 seafood processors, none in Kasaan — nearest Hollis Bay Seafoods + Craig/Klawock/Ketchikan) · Coast Pilot 8 ch. 5 ¶261–295 entrance between Island Point & Grindall Island, SE-storm seas "rough and treacherous for small craft", High Island Light, Patterson Island 1-fathom rock, Black Rock, former cannery wharf + state float, Kasaan Light · City of Kasaan float & floating breakwater, KXA seaplane base, city fuel farm (city services page updated 11/12/26: 24/7, card only; older guide said limited/by schedule), Haida village, Totem Trail & Chief Son-i-Hat Whale House, 23.1-ft Christmas Eve drop (19.4 → −3.7 ft; Hollis 23.5, Thorne Bay 23.6, Craig 15.2) · PD 1908 Case Gorman & Co. cannery photo + PD 2016 USFS canoe photo + 3 original SVGs · [pages/kasaan-tides.html](pages/kasaan-tides.html) · shipped 2026-12-10 · sponsor + aff
- [x] Whale Pass, AK tides — NOAA `9450938` (Thorne Island, Whale Passage; subordinate to Ketchikan 9450460: HW +12 min ×1.04, LW +1 min ×0.98) — swapped in for the ports.csv pick `9450937` El Capitan Passage, which is on the far side of the island and Sitka-referenced (Christmas Eve range 16.2 ft vs 23.6 ft); `PCT3496` publishes no predictions, so Kashevarof Passage north-entrance current table `PCT3161` bin 1 (nightly via CURRENTS; flood 155°/ebb 335°; Dec peak 2.6-kt ebb Christmas Day, 2.5-kt flood) · NWS PKZ036 Clarence Strait (town returns land zone AKZ328; bay, pass and Kashevarof water points return PKZ036; STORM WARNING THROUGH SATURDAY at fetch, S 45 kt/14 ft Sat, SE storm force 50 kt/17 ft Tue–Wed; AKZ328 Wind Advisory) · NDBC WGXA2/CDEA2/SPXA2 (all fresh; nearest LCNA2 Lincoln Island has no met data) · FAA Whale Pass VWOS 1113 (4 views + 360°), Level Island 3, Edna Bay 226 (east cam out of order), Thorne Bay VWOS 1110 cams (all fresh; Coffman Cove 247 still in maintenance, unlinked) · 8 news links · 43-row directory (10 seafood processors, none in Whale Pass — nearest Snow Pass Seafoods, Coffman Cove + Wrangell/Craig/Klawock/Petersburg) · Coast Pilot 8 ch. 5 ¶431–441 north entrance daybeacons + uncharted 1.5-fathom rocks, west-side reef, use the south entrance without local knowledge, 'no reliable source of services', Exchange Cove anchorage, Kashevarof eddies · City of Whale Pass harbor (basic: no power, water or fuel; harbormaster 907-846-5233), 96Z seaplane base (boat/seaplane congestion), Last Chance Gas Station (land-based; chamber web says no diesel vs 2025 guide gas+diesel), floatplane mail twice weekly, 2017 incorporation, 23.6-ft Christmas Eve drop (19.8 → −3.8 ft; Ketchikan 22.9, El Capitan 16.2) · PD 2024 USFS Cavern Lake Cave + PD 2008 USFS El Capitan Cave photos + 3 original SVGs · POW overview now ten stations (Whale Pass row + fuel row) · [pages/whale-pass-tides.html](pages/whale-pass-tides.html) · shipped 2026-12-11 · sponsor + aff
- [x] Edna Bay, AK tides — NOAA `9450859` (Edna Bay; subordinate to Sitka 9451600: HW −20 min/+0.9 ft, LW −8 min/+0.0 ft) + Warren Channel current table `SEA0622` bin 1 (nightly via CURRENTS; flood 349°/ebb 171°; Dec peak 3.9-kt ebb and 3.2-kt flood Christmas Eve vs Coast Pilot averages 2.4/1.4 kt) — ports.csv pick `SEA0623` Davidson Inlet returns 'Currents are weak and variable' · NWS PKZ641 Dixon Entrance to Cape Decision (harbor point) + PKZ035 Sumner Strait (Warren Channel/Sumner Strait points); town returns land zone AKZ328; Small Craft Advisory then Gale Warning (SE 35–45 kt, gusts 55, seas 23–28 ft) Sun–Mon at fetch, SE storm force 50 kt/28 ft Tue · NDBC CDEA2/CRGA2/46145 (all fresh) · FAA Edna Bay 226 (3 views; east cam out of order), Whale Pass VWOS 1113, Klawock 25, Craig VWOS 1151, Level Island 3 cams (all fresh; Coffman Cove 247 still in maintenance and the ednabayalaska.net community cam showed no current image — both unlinked) · 5 news links · 48-row directory (9 seafood processors, none in Edna Bay — 5 Sea Otter Sound/POW oyster farms + E.C. Phillips & Silver Bay Craig, Wildfish Klawock, Silver Bay Petersburg; local rows: Edna Bay Harbor/DOT float, city Bulk Fuel Facility, general store + USPS CPU, Edna Bay Cabins, Wickware Construction welding, city volunteer EMS, seaplane float, Taquan) · Coast Pilot 8 ch. 6 ¶578–588 Entrance Island reefs/shoals, Edna Bay Light 3 inner channel (local knowledge only), 1986 5-ft reef at the T-float, SW-corner small-boat shelter, Cosmos Pass (5 ft, ≤3 kt) + ch. 7 ¶42–43 Warren Channel rips · Friday-only (4–6 PM) city bulk fuel (gas, #2 diesel, heating oil), store/post office Tue–Sat 2–4 PM, no cell service, 16.1-ft Christmas Eve drop (13.5 → −2.6 ft; Whale Pass 23.6), all December minus tides after dark · PD c.1912 Thwaites Shakan (Kosciusko Island) + PD 2006 DiPaolo Edna Bay photos + 3 original SVGs · POW overview now eleven stations (Edna Bay row + fuel row) · [pages/edna-bay-tides.html](pages/edna-bay-tides.html) · shipped 2026-12-12 · sponsor + aff
- [x] Auke Bay (Juneau), AK tides (#29) — NOAA `9452263` (Auke Bay; subordinate to Juneau 9452210: HW −6 min/−0.4 ft, LW −3 min) + Saginaw Channel current table `SEA0818` bin 1 (2 mi E of Point Retreat; nightly via CURRENTS; flood 151°/ebb 355°; Dec peaks only 0.7-kt ebb Dec 24 and 0.6-kt flood Dec 25) — ports.csv pick `SEA0815` Coghlan Island returns 'Currents are weak and variable' and `SEA0814` Portland Island peaks ~0.3 kt · NWS PKZ031 Stephens Passage (harbor + bay-mouth coastal-zone lookups) + PKZ013 Southern Lynn Canal; Gale Warning both zones at fetch (9 PM Sun Dec 13) · NDBC SRXA2 Statter Harbor/ABYA2 Auke Bay Lab Dock/PTLA2 Portland Island (all fresh; no wave buoy nearby) · FAA Lena Point 257, Douglas Island 847, Juneau Tram 849 + PAJN map (pages load, sites listed active; image age not machine-verifiable — FAA API needs auth) · 5 Juneau news links · 67-row directory (7 seafood processors: Alaska Glacier Seafoods Auke Nu Cove + 6 Juneau; new verified Auke Bay rows: DeHart's Auke Bay Store (grocery/bait/liquor/gas), Auke Bay Pizza Co., Chan's Thai Kitchen, Squires Laundry & Showers, Auke Bay Motor Lodge, USPS Auke Bay, CBJ Statter 48-ft grid, Amalga Harbor ramp; the rest copied from the verified Juneau rows and labeled by place) · Coast Pilot 8 ch. 9 ¶261–275: Coghlan Island entrance, no anchoring within 400 ft of the Statter breakwater, 80–120 ft alongside the floats, 48-ft grid, USCG patrol boat, Fisherman's Bend (180 craft, 4-t crane), ABLF + private 45-ton boatlift, Portland Island 0.7-mi reef · CBJ Statter facts (≈450 vessels max, 70 stalls, VHF 16/74, 10-day rule May–Oct, winter office M–F 8–4:30) · Petro Marine Statter + Delta Western Auke Bay fuel · 23.7-ft Christmas Eve drop (19.5 → −4.2 ft), every December minus tide after dark · Gillfoto 1996 aerial (CC BY-SA 3.0) + Statter Harbor winter 2012 (CC BY-SA 4.0) photos + 3 original SVGs · linked from the Juneau page lede, Juneau haul-out section, index, all port pages · The Hot Bite (Statter Harbor) shows permanently closed — not listed · [pages/auke-bay-tides.html](pages/auke-bay-tides.html) · shipped 2026-12-13 · sponsor + aff
- [x] Kodiak directory deepened (+12 non-processor rows: City of Kodiak tidal grids to 350 tons and harbormaster gear storage/used-oil & bilge disposal from the City Port Information page; Kodiak Canvas Company (first canvas listing); Alaska Marine Surveyors, Inc. and Watermark Marine Surveying (first surveyors); Sutliff's Ace Hardware (first hardware); six charters with public emails from the Kodiak Visitors Center 2026 charter guide — Kodiak Island Charters, Salmon Crazy Adventures, Ground Zero Kodiak, Kodiak Sea Adventures, Kodiak Predator Adventures, 31 and Done Charters; 49 → 61). Oldest directory not recently deepened (last 2026-11-16); Kodiak processors still held with the five-port pack. Excluded: Kodiak Charters & Hunts (Larsen Bay, not Kodiak city); Petro One Kodiak propane (station page does not clearly confirm propane); a Kodiak laundromat found only on map aggregators. groundzerokodiak.com and 31anddonecharters.com did not load for us — listed without links · 2026-12-12
- [x] Dutch Harbor directory deepened (+7 non-processor rows: City of Unalaska Robert Storrs Small Boat Harbor (71 slips, transient to 60 ft), Spit Dock (2,400 ft, to 300 ft) and Unalaska Marine Center/USCG Dock (Matson cranes, North Pacific Fuel) from the city's facility pages; Grand Aleutian Hotel, Harbor View Inn, Harborview Liquor Store (first liquor listing) and Harbor View Bar & Grill from the hotel site; 43 → 50; processors still held with the five-port pack) · 2026-12-13
- [x] Webcam check 2026-12-12: FAA WeatherCams Port Alexander (site 182) has posted no image since 2026-12-09 4:42 PM AKST — link removed from the Port Alexander page with a dated note (Sitka/Kake cams still linked). All other 37 linked FAA sites fresh; non-FAA cam pages all loaded (MXAK Blueview Homer Spit app loads in a browser fetch only) · 2026-12-12
- [x] Kenai directory deepened (+5 rows / 4 businesses: ATEC Marine aluminum boat builder & metal fabrication + propeller repair (listed under repair and welding), ARG Industrial Kenai branch rigging/hose/marine supply, Kenai Welding steel fabrication/trailers/dip nets, Alaska Marine Services LLC water taxi & freight; 53 → 58). Oldest Southcentral directory not recently deepened (last 2026-11-20). ATEC/AMS/ARG sites show bot checks to curl but load in a browser, kept linked · 2026-12-10
- [x] Link cleanup 2026-12-10: Fish From Trish (Ward Cove) website now shows injected online-casino spam text — link removed on Ketchikan, Thorne Bay, Hollis and Kasaan rows (listing kept). Haines Borough site moved: old /ports, /ports/page/* and /media/* URLs now 404 — repointed to /portsandharbors and /ports-feeschedule on Haines page, haul-out directory, businesses.csv and pages.json · 2026-12-10

---

## Phase 1 — Priority hubs (search demand + revenue)

Ship these early; they unlock fleet/sponsor deals and organic search.

**Next up (2026-12-14):** Anchorage path first — Seward and Anchorage drafts still await Jason's OK (no approval found in BACKLOG or draft notes on 2026-12-13; do not ship without it). Next fresh build without approvals: Kupreanof (#45, Petersburg `9451439` + `PCT3796`; across Wrangell Narrows from Petersburg — check for a closer subordinate station) → Metlakatla (#46) → then Southcentral fill (Seldovia, Ninilchik/Anchor Point) while Seward/Anchorage wait. Hyder (#41) held for Jason's call: road access and most services run through Stewart, BC, and Jason does no business in Canada. Auke Bay shipped 2026-12-13; Edna Bay 2026-12-12. Dutch Harbor/Unalaska/Kodiak processor rows stay held with the five-port pack.

1. ~~**Dutch Harbor / Amaknak, AK tides** — NOAA `9462611`~~ *(shipped 2026-11-05)*
2. ~~**Unalaska, AK tides** — NOAA `9462620` (Unalaska, 0.7km) · current `UNI1015` (0.7km) · fleet + sponsor + aff~~ *(shipped 2026-11-05)*
3. ~~**Kodiak, AK tides** — NOAA `9457261` (Kodiak, Port of Kodiak, 1.4km) · current `KOD0903` (0.8km) · fleet + sponsor + aff~~ *(shipped 2026-11-06)*
4. **Anchorage (Port of Alaska), AK tides** — NOAA `9455920` (ANCHORAGE, Knik Arm, 0.7km) · current `PCT5146` (1.1km) · fleet + sponsor + aff
5. **Seattle (Elliott Bay), WA tides** — NOAA `9447130` (SEATTLE (Madison St.), Elliott Bay, 0.5km) · current `PUG1506` (2.0km) · fleet + sponsor + aff
6. **San Diego, CA tides** — NOAA `9410170` (SAN DIEGO (Broadway), 0.2km) · current `PCT0076` (0.3km) · fleet + sponsor + aff
7. **Los Angeles / San Pedro, CA tides** — NOAA `9410660` (LOS ANGELES (Outer Harbor), 2.2km) · current `lb0101` (8.0km) · fleet + sponsor + aff
8. **Long Beach, CA tides** — NOAA `9410678` (Long Beach Fire Boat Pier, 0.7km) · current `lb0101` (4.8km) · fleet + sponsor + aff
9. **San Francisco, CA tides** — NOAA `9414305` (San Francisco, North Point, Pier 41, 0.8km) · current `SFB1206` (0.7km) · fleet + sponsor + aff
10. **Vancouver, BC tides** — CHS `07735` (Vancouver, 0.9km) · fleet + sponsor + aff
11. ~~**Homer, AK tides** — NOAA `9455558` (Homer, Coal Point, Kachemak Bay, 9.0km) · current `COI0421` (9.5km) · sponsor + aff~~ *(shipped 2026-11-08)*
12. **Oakland, CA tides** — NOAA `9414764` (Oakland Inner Harbor, 0.2km) · current `SFB1214` (0.5km) · fleet + sponsor + aff
13. **Seward, AK tides** — NOAA `9455090` (Seward, Resurrection Bay, 1.9km) · sponsor + aff
14. **Astoria, OR tides** — NOAA `9439026` (Astoria (Youngs Bay), Oreg., 2.0km) · current `PCT1146` (3.2km) · sponsor + aff
15. **Newport, OR tides** — NOAA `9435385` (YAQUINA USCG STA, NEWPORT, 1.2km) · current `PCT1081` (1.6km) · sponsor + aff
16. **Tacoma (Commencement Bay), WA tides** — NOAA `9446484` (Tacoma, Commencement Bay, Sitcum Waterway, 0.5km) · current `PUG1521` (7.4km) · fleet + sponsor + aff
17. **Eureka / Humboldt Bay, CA tides** — NOAA `9418801` (Eureka, 0.5km) · current `PCT1026` (2.0km) · sponsor + aff
18. ~~**Juneau, AK tides** — NOAA `9452210` (Juneau, 0.6km) · current `SEA0801` (0.7km) · sponsor + aff~~ *(shipped 2026-11-13)*
19. ~~**Ketchikan, AK tides** — NOAA `9450460` (Ketchikan, 1.7km) · current `PCT2786` (0.7km) · sponsor + aff~~ *(shipped 2026-11-14)*
20. ~~**Sitka, AK tides** — NOAA `9451600` (Sitka, 0.9km) · current `PCT4166` (0.4km) · sponsor + aff~~ *(shipped 2026-11-15)*
21. ~~**Valdez, AK tides** — NOAA `9454240` (VALDEZ, Port Valdez, 1.0km) · current `PWS0746` (1.4km) · fleet + sponsor + aff~~ *(shipped 2026-11-09)*
22. **Prince Rupert, BC tides** — CHS `09354` (Prince Rupert, 0.3km) · fleet + sponsor + aff
23. **Victoria, BC tides** — CHS `07120` (Victoria Harbour, 0.3km) · sponsor + aff
24. **Coos Bay, OR tides** — NOAA `9432845` (Coos Bay, 1.6km) · current `PCT1061` (10.1km) · fleet + sponsor + aff

---

## Phase 2 — Southeast Alaska town tides

25. ~~**Juneau, AK tides** — NOAA `9452210` (Juneau, 0.6km) · current `SEA0801` (0.7km) · sponsor + aff *(also Phase 1 hub)*~~ *(shipped 2026-11-13)*
26. ~~**Ketchikan, AK tides** — NOAA `9450460` (Ketchikan, 1.7km) · current `PCT2786` (0.7km) · sponsor + aff *(also Phase 1 hub)*~~ *(shipped 2026-11-14)*
27. ~~**Sitka, AK tides** — NOAA `9451600` (Sitka, 0.9km) · current `PCT4166` (0.4km) · sponsor + aff *(also Phase 1 hub)*~~ *(shipped 2026-11-15)*
28. ~~**Angoon, AK tides** — NOAA `9451895` (Killisnoo, 3.9km) · current `PCT4106` (0.4km) · sponsor + aff~~ *(shipped 2026-11-27)*
29. ~~**Auke Bay (Juneau), AK tides** — NOAA `9452263` (Auke Bay, 0.1km) · current `SEA0815` (3.5km) · sponsor + aff~~ *(shipped 2026-12-13; current table SEA0818 Saginaw Channel)*
30. ~~**Baranof Warm Springs, AK tides** — NOAA `9451625` (Baranof, Warm Spring Bay, 0.5km) · current `PCT4081` (12.9km) · sponsor + aff~~ *(shipped 2026-12-01)*
31. ~~**Bartlett Cove (Glacier Bay), AK tides** — NOAA `9452534` (Bartlett Cove, Glacier Bay, 0.2km) · current `SEA0847` (8.7km) · sponsor + aff~~ *(covered by the Gustavus page, 2026-11-25)*
32. ~~**Coffman Cove, AK tides** — NOAA `9450906` (Beck Island, Clarence Strait, 4.2km) · current `PCT3036` (8.0km) · sponsor + aff~~ *(shipped 2026-12-06)*
33. ~~**Craig, AK tides** — NOAA `9450551` (Craig, Klawock Inlet, 1.4km) · current `PCT3356` (0.8km) · sponsor + aff~~ *(shipped 2026-11-21)*
34. ~~**Edna Bay, AK tides** — NOAA `9450859` (Edna Bay, 0.3km) · current `SEA0623` (9.6km) · sponsor + aff~~ *(shipped 2026-12-12; current table SEA0622 Warren Channel)*
35. ~~**Elfin Cove, AK tides** — NOAA `9452634` (Elfin Cove, Port Althorp, 0.0km) · current `SEA0831` (1.2km) · sponsor + aff~~ *(shipped 2026-11-22)*
36. ~~**Gustavus, AK tides** — NOAA `9452534` (Bartlett Cove, Glacier Bay, 9.8km) · current `SEA1001` (11.5km) · sponsor + aff~~ *(shipped 2026-11-25)*
37. ~~**Haines, AK tides** — NOAA `9452435` (Haines Inlet, 0.9km) · current `SEA0825` (5.0km) · sponsor + aff~~ *(shipped 2026-11-20)*
38. ~~**Hollis, AK tides**~~ *(shipped 2026-12-08)* — NOAA `9450544` (Hollis Anchorage, 0.5km) · current `SEA0709` (21.1km) · sponsor + aff
39. ~~**Hoonah, AK tides** — NOAA `9452438` (Hoonah, Port Fredrick, 0.3km) · current `SEA0839` (10.8km) · sponsor + aff~~ *(shipped 2026-11-24)*
40. ~~**Hydaburg, AK tides** — NOAA `9450364` (HYDABURG, SUKKWAN STRAIT, 0.8km) · current `PCT3256` (1.1km) · sponsor + aff~~ *(shipped 2026-12-05)*
41. **Hyder, AK tides** — NOAA `9450831` (Hyder, Portland Canal, 1.4km) · current `PCT2731` (3.9km) · sponsor + aff *(hold for Jason: access/services via Stewart, BC)*
42. ~~**Kake, AK tides** — NOAA `9451528` (Kake Harbor, Keku Strait, 4.4km) · current `SEA0505` (1.2km) · sponsor + aff~~ *(shipped 2026-11-29)*
43. ~~**Kasaan, AK tides** — NOAA `9450581` (Kasaan, 0.8km) · current `SEA0709` (6.8km) · sponsor + aff~~ *(shipped 2026-12-10)*
44. ~~**Klawock, AK tides** — NOAA `9450618` (Shinaku Inlet, 5.5km) · current `SEA0901` (7.5km) · sponsor + aff~~ *(shipped 2026-12-07)*
45. **Kupreanof, AK tides** — NOAA `9451439` (Petersburg, 1.6km) · current `PCT3796` (0.8km) · sponsor + aff
46. **Metlakatla, AK tides** — NOAA `9450314` (Metlakatla, Port Chester, 0.3km) · current `PCT2886` (0.6km) · sponsor + aff
47. ~~**Naukati Bay, AK tides** — NOAA `9450817` (Tuxekan, 0.5 mile south of, 2.4km) · current `PCT3456` (2.4km) · sponsor + aff~~ *(shipped 2026-12-09)*
48. ~~**Pelican, AK tides** — NOAA `9452611` (Pelican Harbor, Lisianski Inlet, AK, 0.3km) · current `SEA0851` (8.9km) · sponsor + aff~~ *(shipped 2026-11-23)*
49. ~~**Point Baker, AK tides** — NOAA `9451095` (Port Protection, Prince of Wales Island., 5.1km) · current `SEA0606` (2.7km) · sponsor + aff~~ *(shipped 2026-12-03 with Port Protection)*
50. ~~**Port Alexander, AK tides** — NOAA `9451054` (Port Alexander, Baranof Island, 0.4km) · current `PCT4061` (12.2km) · sponsor + aff~~ *(shipped 2026-11-30)*
51. ~~**Port Protection, AK tides** — NOAA `9451095` (Port Protection, Prince of Wales Island., 1.6km) · current `SEA0606` (2.3km) · sponsor + aff~~ *(shipped 2026-12-03)*
52. **Saxman, AK tides** — NOAA `9450460` (Ketchikan, 2.5km) · current `PCT2781` (0.5km) · sponsor + aff
53. ~~**Skagway, AK tides** — NOAA `9452400` (Skagway, Taiya Inlet, 1.2km) · current `SEA0824` (1.6km) · sponsor + aff~~ *(shipped 2026-11-19)*
54. ~~**Tenakee Springs, AK tides** — NOAA `9452386` (Tenakee Springs, Tenakee Inlet, 0.1km) · current `PCT4111` (22.9km) · sponsor + aff~~ *(shipped 2026-11-26)*
55. ~~**Thorne Bay, AK tides** — NOAA `9450625` (Lindeman Cove, 9.6km) · current `PCT3026` (12.5km) · sponsor + aff~~ *(shipped 2026-12-04)*
56. ~~**Whale Pass, AK tides** — NOAA `9450937` (El Capitan Passage, S. of Devilfish Bay, 11.4km) · current `PCT3496` (9.1km) · sponsor + aff~~ *(shipped 2026-12-11 on NOAA `9450938` Thorne Island, Whale Passage + `PCT3161` Kashevarof Passage)*
57. ~~**Wrangell, AK tides** — NOAA `9451204` (Wrangell, Wrangell Island, 0.6km) · current `PCT3126` (1.5km) · sponsor + aff~~ *(shipped 2026-11-16)*
58. ~~**Yakutat, AK tides** — NOAA `9453220` (Yakutat, Yakutat Bay, 0.4km) · sponsor + aff~~ *(shipped 2026-11-18)*

---

## Phase 3 — SE AK harbors, fuel, haul-out & safety (sponsor / reg)

59. **Petersburg harbor directory** — city/borough + harbor office links only · sponsor
60. **Juneau harbors directory (Aurora / Harris / Douglas / Statter)** — CBJ official · sponsor *(core contacts, fuel docks, ABLF, grid and bridge clearance folded into Juneau tide page 2026-11-13; standalone page optional)*
61. **Ketchikan harbors directory** — city official · sponsor *(harbormaster, six city harbors, grids, fuel docks, and the city booklet's marine industries list folded into Ketchikan tide page 2026-11-14; standalone page optional)*
62. **Sitka harbors directory** — city official · sponsor *(Harbor Dept contacts, five harbors, City Wall, grid, fuel docks, GPIP haul-out, and Highmark vendor list folded into Sitka tide page 2026-11-15; standalone page optional)*
63. **Wrangell harbor directory** — city official · sponsor *(harbormaster, three basins, City Dock, grids, MSC lifts, fuel dock, and harbor vendor list folded into Wrangell tide page 2026-11-16; standalone page optional)*
64. **SE Alaska fuel docks shortlist** — published operator/harbor pages only · sponsor + aff
65. **SE Alaska haul-out / shipyard shortlist** — published yards only · fleet + sponsor
66. **Cold-water & immersion safety hub** — USCG / Alaska Sea Grant cites · reg → aff
67. **Float plan & voyage checklist** — USCG NavCen / Safe Boating · reg → fleet
68. **NWS marine forecast zones for SE AK (PKZ…)** — zone deep links · reg
69. **ADF&G SE sport fishing regs landing** — ADF&G deep link · reg
70. **ADF&G emergency orders — how to check** — official EO pages · reg + commercial
71. **NOAA chart viewer shortcuts (Wrangell Narrows / Frederick Sound)** — official charts · fleet

---

## Phase 4 — Southcentral Alaska tides

72. **Anchorage (Port of Alaska), AK tides** — NOAA `9455920` (ANCHORAGE, Knik Arm, 0.7km) · current `PCT5146` (1.1km) · fleet + sponsor + aff *(also Phase 1 hub)*
73. **Homer, AK tides** — NOAA `9455558` (Homer, Coal Point, Kachemak Bay, 9.0km) · current `COI0421` (9.5km) · sponsor + aff *(also Phase 1 hub)*
74. **Seward, AK tides** — NOAA `9455090` (Seward, Resurrection Bay, 1.9km) · sponsor + aff *(also Phase 1 hub)*
75. ~~**Valdez, AK tides** — NOAA `9454240` (VALDEZ, Port Valdez, 1.0km) · current `PWS0746` (1.4km) · fleet + sponsor + aff *(also Phase 1 hub)*~~ *(shipped 2026-11-09)*
76. ~~**Cordova, AK tides** — NOAA `9454050` (CORDOVA, 1.7km) · current `PWS0734` (3.3km) · sponsor + aff~~ *(shipped 2026-11-12)*
77. ~~**Whittier, AK tides** — NOAA `9454949` (Whittier, Passage Canal, 1.2km) · current `PWS0703` (18.0km) · sponsor + aff~~ *(shipped 2026-11-10)*
78. **Anchor Point, AK tides** — NOAA `9455606` (Anchor Point, 2.1km) · current `COI1203` (11.9km) · sponsor + aff
79. **Chenega Bay, AK tides** — NOAA `9454764` (Sawmill Bay, Evans Island, 3.4km) · current `PWS0715` (2.1km) · sponsor + aff
80. **Halibut Cove, AK tides** — NOAA `9455556` (Halibut Cove, Kachemak Bay, 0.3km) · current `COI0422` (8.2km) · sponsor + aff
81. ~~**Kenai / City Dock, AK tides** — NOAA `9455742` (Kenai City Pier, 2.4km) · current `PCT5016` (1.5km) · sponsor + aff~~ *(shipped 2026-11-11)*
82. **Nikiski, AK tides** — NOAA `9455760` (NIKISKI, 0.1km) · current `COI0801` (0.4km) · sponsor + aff
83. **Ninilchik, AK tides** — NOAA `9455653` (Ninilchik, 1.0km) · current `PCT4976` (17.5km) · sponsor + aff
84. **Port MacKenzie, AK tides** — NOAA `9455934` (Port MacKenzie, 0.1km) · current `COI0211` (0.1km) · sponsor + aff
85. **Seldovia, AK tides** — NOAA `9455500` (SELDOVIA, Kachemak Bay, 0.5km) · current `COI0513` (5.5km) · sponsor + aff
86. **Tatitlek, AK tides** — NOAA `9454374` (Busby Island, 6.7km) · current `PWS0738` (6.6km) · sponsor + aff

---

## Phase 5 — Southcentral harbors & fleet hubs

87. **Anchorage / Ship Creek small-boat & Port of Alaska link hub** — official port pages · fleet + sponsor
88. **Seward harbor & boat harbor directory** — city/port official · sponsor
89. **Homer harbor directory** — city official · sponsor
90. **Whittier harbor / tunnel timing notes (links only)** — official · sponsor *(folded into Whittier tide page 2026-11-10: tunnel schedule, harbor, Barry Arm, AMHS, rail links)*
91. **Valdez harbor & Port of Valdez hub** — official · fleet
92. **Cook Inlet commercial traffic / weather brief (links)** — NWS + NOAA · fleet
93. ~~**Prince William Sound ports overview** — Valdez/Cordova/Whittier cross-links · fleet~~ *(shipped 2026-11-17)*

---

## Phase 6 — Kodiak Island port communities

Own region per product plan. Includes city harbors and village ports (Port Lions, Ouzinkie, Old Harbor, Larsen Bay, Akhiok, Karluk, Alitak). Kodiak itself is also a Phase 1 hub.

94. **Kodiak, AK tides** — NOAA `9457261` (Kodiak, Port of Kodiak, 1.4km) · current `KOD0903` (0.8km) · fleet + sponsor + aff *(also Phase 1 hub)*
95. **Akhiok, AK tides** — NOAA `9457773` (Moser Bay (Trap Point), 6.4km) · current `KOD0918` (21.8km) · sponsor + aff
96. **Alitak / Lazy Bay, AK tides** — NOAA `9457804` (Alitak, Lazy Bay, 0.0km) · current `KOD0918` (16.6km) · sponsor + aff
97. **Karluk, AK tides** — NOAA `9457724` (Larsen Bay, 28.1km) · current `KOD0922` (25.3km) · sponsor + aff
98. **Larsen Bay, AK tides** — NOAA `9457724` (Larsen Bay, 1.0km) · current `KOD0924` (0.6km) · sponsor + aff
99. **Old Harbor, AK tides** — NOAA `9457527` (Old Harbor, 0.0km) · current `KOD0912` (3.0km) · sponsor + aff
100. **Ouzinkie, AK tides** — NOAA `9457287` (Ouzinkie, Spruce Island, 0.3km) · current `KOD0933` (1.9km) · sponsor + aff
101. **Port Lions, AK tides** — NOAA `9457391` (Port Lions, AK, 1.1km) · current `KOD0932` (7.7km) · sponsor + aff

---

## Phase 7 — Kodiak harbor & shipyard directory

102. **Kodiak harbor & shipyard directory** — official city/port links · fleet + sponsor
103. **Kodiak Island village harbors shortlist** — Port Lions / Ouzinkie / Old Harbor / Larsen Bay / Akhiok · sponsor + commercial

---

## Phase 8 — Aleutian Chain & Alaska Peninsula ports

Own region per product plan. Full chain coverage: Unalaska/Dutch Harbor, Akutan, King Cove, Cold Bay, Sand Point, Adak, Atka, Nikolski, False Pass, Chignik, Perryville, Port Heiden, Nelson Lagoon. Dutch Harbor & Unalaska are also Phase 1 hubs.

104. **Dutch Harbor / Amaknak, AK tides** — NOAA `9462611` (Dutch Harbor, Amaknak Island, 0.4km) · current `UNI1015` (1.6km) · fleet + sponsor + aff *(also Phase 1 hub)*
105. ~~**Unalaska, AK tides** — NOAA `9462620` (Unalaska, 0.7km) · current `UNI1015` (0.7km) · fleet + sponsor + aff~~ *(shipped 2026-11-05; also Phase 1 hub)*
106. **Sand Point, AK tides** — NOAA `9459450` (SAND POINT, POPOF ISLAND, 1.0km) · current `PCT5406` (1.4km) · sponsor + aff
107. **King Cove, AK tides** — NOAA `9459881` (King Cove, 1.0km) · sponsor + aff
108. **Adak, AK tides** — NOAA `9461380` (Sweeper Cove, Kuluk Bay, Adak Island, 2.9km) · current `PCT5646` (19.0km) · sponsor + aff
109. **Akutan, AK tides** — NOAA `9462694` (Akutan, Akutan Island, 0.4km) · current `UNI1008` (6.1km) · sponsor + aff
110. **Cold Bay, AK tides** — NOAA `9459949` (Cold Bay, 2.9km) · current `PCT5431` (26.2km) · sponsor + aff
111. **Chignik, AK tides** — NOAA `9458917` (Chignik, Anchorage Bay, 0.9km) · sponsor + aff
112. **Atka, AK tides** — NOAA `9461710` (Atka, Nazan Bay, 4.4km) · sponsor + aff
113. **False Pass, AK tides** — NOAA `9462955` (False Pass, Isanotski Strait, 0.5km) · current `UNI1901` (1.6km) · sponsor + aff
114. **Nelson Lagoon, AK tides** — NOAA `9463502` (Port Moller, 39.0km) · current `PCT5761` (29.2km) · sponsor + aff
115. **Nikolski, AK tides** — NOAA `9462450` (Nikolski, 0.4km) · sponsor + aff
116. **Perryville, AK tides** — NOAA `9459085` (Chiachi Island (east side), 8.2km) · sponsor + aff
117. **Port Heiden, AK tides** — NOAA `9464075` (Meshik, Port Heiden, 5.4km) · current `PCT5771` (15.7km) · sponsor + aff

---

## Phase 9 — Aleutian / Peninsula fleet hubs

118. **Dutch Harbor / Unalaska port & services hub** — official city/port links · fleet
119. **Aleutian chain transit ports shortlist** — Adak / Unalaska / Sand Point / King Cove / Cold Bay · fleet
120. **Bering Sea weather & ice notice deep links** — NWS/NIC official · fleet

---

## Phase 10 — Bristol Bay & Pribilof Islands

121. **Naknek / Port of Bristol Bay, AK tides** — NOAA `9465203` (Naknek, Naknek River, 1.8km) · current `PCT5781` (4.7km) · sponsor + aff
122. **St. Paul Island, AK tides** — NOAA `9464212` (Village Cove, St. Paul Island, 1.1km) · current `PCT5861` (11.4km) · sponsor + aff
123. **Aleknagik, AK tides** — NOAA `9465374` (Snag Point, 27.7km) · sponsor + aff
124. **Clarks Point, AK tides** — NOAA `9465261` (Nushagak Bay (Clarks Point), 0.1km) · current `PCT5811` (2.6km) · sponsor + aff
125. **Dillingham, AK tides** — NOAA `9465374` (Snag Point, 0.6km) · current `PCT5811` (24.1km) · sponsor + aff
126. **Egegik, AK tides** — NOAA `9464874` (Egegik, Egegik River, 0.1km) · sponsor + aff
127. **King Salmon, AK tides** — NOAA `9465149` (King Salmon Airport, 1.9km) · current `PCT5781` (16.5km) · sponsor + aff
128. **St. George Island, AK tides** — NOAA `9463888` (St. George, St. George Island, 0.4km) · sponsor + aff
129. **Togiak, AK tides** — NOAA `9465182` (Black Rock, Walrus Islands, 40.8km) · sponsor + aff
130. **St. Marys, AK tides** — tide station **UNKNOWN** — verify before shipping · sponsor + aff

---

## Phase 11 — Bristol Bay season planning

131. **Bristol Bay season planning hub (tides + ADF&G/NMFS links)** — no invented openers · fleet + commercial

---

## Phase 12 — Arctic & Western Alaska

132. **Nome, AK tides** — NOAA `9468756` (NOME, 1.7km) · sponsor + aff
133. **Bethel, AK tides** — NOAA `9466477` (Bethel, 0.9km) · sponsor + aff
134. **Kotzebue, AK tides** — NOAA `9490424` (Kotzebue, 0.7km) · sponsor + aff
135. **Point Hope, AK tides** — NOAA `9491873` (Point Hope, 3.4km) · sponsor + aff
136. **Prudhoe Bay / Deadhorse, AK tides** — NOAA `9497645` (PRUDHOE BAY, 9.6km) · sponsor + aff
137. **Red Dog / Delong Terminal, AK tides** — NOAA `9491094` (Red Dog Dock, 0.4km) · sponsor + aff
138. **Unalakleet, AK tides** — NOAA `9468333` (Unalakleet, 0.2km) · sponsor + aff
139. **Utqiagvik (Barrow), AK tides** — NOAA `9494935` (Barrow Offshore, 8.0km) · sponsor + aff
140. **Wainwright, AK tides** — NOAA `9494212` (Wainwright, Chukchi Sea, 1.3km) · sponsor + aff

---

## Phase 13 — Arctic maritime ops

141. **Arctic maritime ops link hub** — USCG District 17 / NWS Arctic · fleet

---

## Phase 14 — Washington ports

142. **Seattle (Elliott Bay), WA tides** — NOAA `9447130` (SEATTLE (Madison St.), Elliott Bay, 0.5km) · current `PUG1506` (2.0km) · fleet + sponsor + aff *(also Phase 1 hub)*
143. **Tacoma (Commencement Bay), WA tides** — NOAA `9446484` (Tacoma, Commencement Bay, Sitcum Waterway, 0.5km) · current `PUG1521` (7.4km) · fleet + sponsor + aff *(also Phase 1 hub)*
144. **Everett, WA tides** — NOAA `9447659` (Everett, 1.6km) · current `PUG1613` (2.7km) · sponsor + aff
145. **Westport, WA tides** — NOAA `9441102` (Westport, Point Chehalis, 1.6km) · current `PCT1316` (2.7km) · sponsor + aff
146. **Port Angeles, WA tides** — NOAA `9444090` (Port Angeles, 0.8km) · current `PCT1371` (1.7km) · sponsor + aff
147. **Port Townsend, WA tides** — NOAA `9444900` (PORT TOWNSEND, 0.6km) · current `PCT1501` (0.7km) · sponsor + aff
148. **Bellingham, WA tides** — NOAA `9449211` (Bellingham, 1.2km) · current `PCT2116` (12.8km) · sponsor + aff
149. **Friday Harbor, WA tides** — NOAA `9449880` (Friday Harbor, San Juan Island, 1.0km) · current `PUG1745` (2.5km) · sponsor + aff
150. **Allyn, WA tides** — NOAA `9446281` (Allyn, Case Inlet, 0.3km) · current `PUG1548` (8.7km) · sponsor + aff
151. **Anacortes, WA tides** — NOAA `9448794` (Anacortes, Guemes Channel, 0.9km) · current `PUG1735` (1.8km) · sponsor + aff
152. **Bremerton, WA tides** — NOAA `9445958` (Bremerton, Sinclair Inlet, Port Orchard, 1.1km) · current `PUG1510` (1.7km) · sponsor + aff
153. **Brownsville, WA tides** — NOAA `9445832` (Brownsville, Port Orchard, 0.1km) · current `PCT1646` (2.7km) · sponsor + aff
154. **Camas-Washougal, WA tides** — NOAA `9440047` (Washougal, 2.5km) · sponsor + aff
155. **Chinook, WA tides** — NOAA `9440573` (Chinook, Baker Bay, Wash., 0.2km) · current `PCT1126` (2.5km) · sponsor + aff
156. **Coupeville, WA tides** — NOAA `9447929` (Coupeville, Penn Cove, Whidbey Island, 0.5km) · current `PUG1625` (6.1km) · sponsor + aff
157. **Dewatto, WA tides** — NOAA `9445388` (Ayock Point, 6.5km) · current `PCT1596` (9.4km) · sponsor + aff
158. **Edmonds, WA tides** — NOAA `9447427` (Edmonds, 0.4km) · current `PUG1503` (4.6km) · sponsor + aff
159. **Grapeview, WA tides** — NOAA `9446366` (Vaughn, Case Inlet, 5.8km) · current `PUG1548` (2.7km) · sponsor + aff
160. **Grays Harbor / Aberdeen, WA tides** — NOAA `9441187` (ABERDEEN, 2.6km) · current `PCT1306` (20.5km) · sponsor + aff
161. **Hoodsport, WA tides** — NOAA `9445478` (Union, 6.1km) · current `PCT1596` (16.2km) · sponsor + aff
162. **Illahee, WA tides** — NOAA `9445958` (Bremerton, Sinclair Inlet, Port Orchard, 4.3km) · current `PUG1514` (2.6km) · sponsor + aff
163. **Ilwaco, WA tides** — NOAA `9440597` (Ilwaco, Baker Bay, Wash., 0.5km) · current `PCT1116` (6.0km) · sponsor + aff
164. **Indianola, WA tides** — NOAA `9445683` (Port Jefferson, 3.6km) · current `PCT1636` (3.7km) · sponsor + aff
165. **Kalama, WA tides** — NOAA `9440357` (Temco Kalama Terminal, 2.4km) · current `PCT1251` (21.5km) · sponsor + aff
166. **Keyport, WA tides** — NOAA `9445719` (Poulsbo, Liberty Bay, 2.8km) · current `PUG1508` (0.6km) · sponsor + aff
167. **Kingston, WA tides** — NOAA `9445639` (Kingston, Appletree Cove, 0.4km) · current `PUG1503` (4.1km) · sponsor + aff
168. **La Push, WA tides** — NOAA `9442396` (La Push, Quillayute River, 0.5km) · current `PCT1321` (1.0km) · sponsor + aff
169. **Longview, WA tides** — NOAA `9440422` (Longview, 0.0km) · current `PCT1251` (8.1km) · sponsor + aff
170. **Lopez Island, WA tides** — NOAA `9449911` (Upright Head, Lopez Island, 6.0km) · current `PUG1746` (3.3km) · sponsor + aff
171. **Manchester, WA tides** — NOAA `9445938` (Clam Bay, Rich Passage, 0.3km) · current `PCT1701` (1.2km) · sponsor + aff
172. **Neah Bay, WA tides** — NOAA `9443090` (NEAH BAY, 1.7km) · current `PUG1642` (9.6km) · sponsor + aff
173. **Olympia (Budd Inlet), WA tides** — NOAA `9446969` (Olympia, Budd Inlet, 1.7km) · current `PUG1540` (10.7km) · sponsor + aff
174. **Orcas Island, WA tides** — NOAA `9449798` (Orcas, Orcas Island, 0.7km) · current `PUG1722` (1.8km) · sponsor + aff
175. **Peninsula / Nahcotta, WA tides** — NOAA `9440747` (Nahcotta, 0.6km) · current `PCT1271` (25.3km) · sponsor + aff
176. **Poulsbo, WA tides** — NOAA `9445719` (Poulsbo, Liberty Bay, 1.1km) · current `PUG1508` (3.3km) · sponsor + aff
177. **Ridgefield, WA tides** — NOAA `9438125` (Multnomah Channel, 6.4km) · sponsor + aff
178. **Shelton (Oakland Bay), WA tides** — NOAA `9446628` (Shelton, Oakland Bay, 1.3km) · current `PCT1896` (4.7km) · fleet + sponsor + aff
179. **Silverdale, WA tides** — NOAA `9445901` (Tracyton, Dyes Inlet, 4.6km) · current `PUG1601` (7.3km) · sponsor + aff
180. **Skagit / La Conner, WA tides** — NOAA `9448558` (La Conner, Swinomish Channel, 0.1km) · current `PUG1628` (6.2km) · sponsor + aff
181. **South Whidbey / Langley, WA tides** — NOAA `9447856` (Sandy Point, Whidbey Island, 2.2km) · current `PUG1618` (1.5km) · sponsor + aff
182. **Tracyton, WA tides** — NOAA `9445901` (Tracyton, Dyes Inlet, 0.7km) · current `PUG1510` (3.7km) · sponsor + aff
183. **Vancouver WA, WA tides** — NOAA `9440083` (Vancouver, 1.2km) · fleet + sponsor + aff
184. **Wahkiakum No. 1 / Cathlamet, WA tides** — NOAA `9439099` (Wauna, 5.1km) · current `PCT1216` (1.7km) · sponsor + aff
185. **Wahkiakum No. 2 / Puget Island, WA tides** — NOAA `9439099` (Wauna, 2.9km) · current `PCT1216` (3.5km) · sponsor + aff
186. **Waterman, WA tides** — NOAA `9445832` (Brownsville, Port Orchard, 2.6km) · current `PCT1646` (2.0km) · sponsor + aff
187. **Willapa Harbor / Raymond, WA tides** — NOAA `9440875` (South Bend, Willapa River, 4.7km) · current `PCT1271` (4.4km) · sponsor + aff

---

## Phase 15 — WA harbors & Puget Sound fleet

188. **WA harbors & fuel docks shortlist** — official marina/port pages · sponsor + aff
189. **Puget Sound fleet planning hub** — multi-station tide index · fleet
190. **Columbia River (WA) ports overview** — Vancouver/Longview/Kalama cross-links · fleet

---

## Phase 16 — Oregon Coast ports

191. **Astoria, OR tides** — NOAA `9439026` (Astoria (Youngs Bay), Oreg., 2.0km) · current `PCT1146` (3.2km) · sponsor + aff *(also Phase 1 hub)*
192. **Newport, OR tides** — NOAA `9435385` (YAQUINA USCG STA, NEWPORT, 1.2km) · current `PCT1081` (1.6km) · sponsor + aff *(also Phase 1 hub)*
193. **Coos Bay, OR tides** — NOAA `9432845` (Coos Bay, 1.6km) · current `PCT1061` (10.1km) · fleet + sponsor + aff *(also Phase 1 hub)*
194. **Brookings-Harbor, OR tides** — NOAA `9430104` (Brookings, Chetco Cove, 1.6km) · sponsor + aff
195. **Garibaldi, OR tides** — NOAA `9437540` (Garibaldi, 0.9km) · current `PCT1096` (2.1km) · sponsor + aff
196. **Bandon, OR tides** — NOAA `9432373` (Bandon, Coquille River, 0.2km) · current `PCT1056` (0.5km) · sponsor + aff
197. **Charleston (Coos Bay), OR tides** — NOAA `9432780` (CHARLESTON, 0.9km) · current `PCT1061` (1.9km) · fleet + sponsor + aff
198. **Coquille River / Myrtle Point, OR tides** — NOAA `9432436` (Rink Creek Entrance, Coquille River, 10.9km) · current `PCT1056` (23.6km) · sponsor + aff
199. **Depoe Bay, OR tides** — NOAA `9435827` (Depoe Bay, 0.3km) · current `PCT1081` (20.8km) · sponsor + aff
200. **Florence / Siuslaw, OR tides** — NOAA `9434032` (Florence, Siuslaw River, 0.2km) · current `PCT1071` (18.6km) · sponsor + aff
201. **Gold Beach, OR tides** — NOAA `9431011` (Gold Beach, Rogue River, 0.2km) · sponsor + aff
202. **Nehalem, OR tides** — NOAA `9437908` (Nehalem, 0.6km) · current `PCT1096` (17.3km) · sponsor + aff
203. **Port Orford, OR tides** — NOAA `9431647` (Port Orford, 0.2km) · sponsor + aff
204. **Reedsport / Umpqua, OR tides** — NOAA `9433501` (Reedsport, 0.7km) · current `PCT1066` (8.2km) · sponsor + aff
205. **Tillamook Bay (POTB), OR tides** — NOAA `9437331` (Tillamook, Hoquarten Slough, 0.4km) · current `PCT1096` (13.3km) · sponsor + aff
206. **Toledo, OR tides** — NOAA `9435362` (TOLEDO, 0.5km) · current `PCT1091` (2.3km) · sponsor + aff
207. **Waldport / Alsea, OR tides** — NOAA `9434939` (Waldport, Alsea Bay, 1.1km) · current `PCT1086` (20.0km) · sponsor + aff

---

## Phase 17 — Oregon Columbia River ports

208. **Cascade Locks, OR tides** — NOAA `9440079` (Beacon Rock State Park, 11.8km) · sponsor + aff
209. **Columbia County / St. Helens, OR tides** — NOAA `9439201` (Saint Helens, 0.7km) · current `PCT1251` (36.0km) · sponsor + aff
210. **Hood River, OR tides** — NOAA `9440079` (Beacon Rock State Park, 40.3km) · sponsor + aff
211. **Portland, OR tides** — NOAA `9439221` (Portland Morrison Street Bridge, 4.9km) · sponsor + aff
212. **The Dalles, OR tides** — NOAA `9440079` (Beacon Rock State Park, 65.0km) · sponsor + aff
213. **Arlington, OR tides** — tide station **UNKNOWN** — verify before shipping · sponsor + aff
214. **Boardman / Morrow, OR tides** — tide station **UNKNOWN** — verify before shipping · sponsor + aff
215. **Umatilla, OR tides** — tide station **UNKNOWN** — verify before shipping · sponsor + aff

---

## Phase 18 — OR harbors shortlist

216. **OR coast harbors & fuel shortlist** — official · sponsor + aff

---

## Phase 19 — California North Coast

217. **Eureka / Humboldt Bay, CA tides** — NOAA `9418801` (Eureka, 0.5km) · current `PCT1026` (2.0km) · sponsor + aff *(also Phase 1 hub)*
218. **Crescent City, CA tides** — NOAA `9419750` (CRESCENT CITY, 0.6km) · sponsor + aff
219. **Shelter Cove, CA tides** — NOAA `9418024` (Shelter Cove, 1.3km) · sponsor + aff
220. **Trinidad, CA tides** — NOAA `9419059` (Trinidad Harbor, 0.4km) · current `PCT1026` (29.4km) · sponsor + aff

---

## Phase 20 — California Central Coast / Bay Area

221. **San Francisco, CA tides** — NOAA `9414305` (San Francisco, North Point, Pier 41, 0.8km) · current `SFB1206` (0.7km) · fleet + sponsor + aff *(also Phase 1 hub)*
222. **Oakland, CA tides** — NOAA `9414764` (Oakland Inner Harbor, 0.2km) · current `SFB1214` (0.5km) · fleet + sponsor + aff *(also Phase 1 hub)*
223. **Monterey, CA tides** — NOAA `9413450` (MONTEREY, MONTEREY BAY, 0.4km) · current `PCT0156` (6.2km) · sponsor + aff
224. **Moss Landing, CA tides** — NOAA `9413617` (General Fish Company Pier, 0.3km) · current `PCT0156` (24.0km) · sponsor + aff
225. **Bodega Bay, CA tides** — NOAA `9415625` (Bodega Harbor entrance, 2.8km) · sponsor + aff
226. **Alameda, CA tides** — NOAA `9414750` (Alameda, 0.2km) · current `SFB1214` (2.6km) · sponsor + aff
227. **Benicia, CA tides** — NOAA `9415111` (Benicia, 2.6km) · current `PCT0741` (1.1km) · sponsor + aff
228. **Berkeley, CA tides** — NOAA `9414816` (Berkeley, 0.9km) · current `SFB1218` (2.6km) · sponsor + aff
229. **Fort Bragg / Noyo Harbor, CA tides** — NOAA `9417426` (NOYO HARBOR, 0.2km) · sponsor + aff
230. **Half Moon Bay / Pillar Point, CA tides** — NOAA `9414131` (Pillar Point Harbor, Half Moon Bay, 0.3km) · current `PCT0171` (8.0km) · sponsor + aff
231. **Pittsburg / Antioch, CA tides** — NOAA `9415096` (Pittsburg, New York Slough, 0.4km) · current `PCT0886` (1.2km) · sponsor + aff
232. **Point Arena / Arena Cove, CA tides** — NOAA `9416841` (ARENA COVE, 0.1km) · sponsor + aff
233. **Port Chicago / Suisun Bay, CA tides** — NOAA `9415144` (PORT CHICAGO, SUISUN BAY, 0.8km) · current `SFB1323` (1.1km) · sponsor + aff
234. **Redwood City, CA tides** — NOAA `9414523` (Redwood City, Wharf 5, 0.3km) · current `SFB1304` (2.5km) · sponsor + aff
235. **Richmond CA, CA tides** — NOAA `9414863` (Chevron Oil Company Pier, Richmond, 2.0km) · current `PCT0661` (1.5km) · sponsor + aff
236. **Santa Cruz, CA tides** — NOAA `9413745` (Santa Cruz, Monterey Bay, 1.5km) · current `PCT0161` (5.4km) · sponsor + aff
237. **Sausalito, CA tides** — NOAA `9414819` (Sausalito, Corps of Engineers Dock, 1.0km) · current `PCT0546` (2.9km) · sponsor + aff
238. **Tomales Bay / Marshall, CA tides** — NOAA `9415339` (Marshall, Tomales Bay, 0.3km) · current `PCT0736` (35.2km) · sponsor + aff
239. **Vallejo, CA tides** — NOAA `9415165` (Vallejo, Mare Island Strait, 1.3km) · current `SFB1317` (3.3km) · sponsor + aff

---

## Phase 21 — California South Coast

240. **San Diego, CA tides** — NOAA `9410170` (SAN DIEGO (Broadway), 0.2km) · current `PCT0076` (0.3km) · fleet + sponsor + aff *(also Phase 1 hub)*
241. **Los Angeles / San Pedro, CA tides** — NOAA `9410660` (LOS ANGELES (Outer Harbor), 2.2km) · current `lb0101` (8.0km) · fleet + sponsor + aff *(also Phase 1 hub)*
242. **Long Beach, CA tides** — NOAA `9410678` (Long Beach Fire Boat Pier, 0.7km) · current `lb0101` (4.8km) · fleet + sponsor + aff *(also Phase 1 hub)*
243. **Marina del Rey, CA tides** — NOAA `9410840` (Santa Monica, Municipal Pier, 5.9km) · current `lb0101` (37.6km) · sponsor + aff
244. **Santa Barbara, CA tides** — NOAA `9411340` (Santa Barbara, 0.1km) · sponsor + aff
245. **Dana Point, CA tides** — NOAA `9410580` (Newport Bay Entrance, Corona del Mar, 23.3km) · sponsor + aff
246. **Ventura, CA tides** — NOAA `9411189` (Ventura, 2.8km) · sponsor + aff
247. **Morro Bay, CA tides** — NOAA `9412110` (PORT SAN LUIS, 24.2km) · sponsor + aff
248. **Alamitos Bay / Seal Beach, CA tides** — NOAA `9410686` (Long Beach, Inner Harbor, 9.3km) · current `lb0101` (7.4km) · sponsor + aff
249. **Avalon (Catalina), CA tides** — NOAA `9410079` (Avalon, Santa Catalina Island, 0.2km) · sponsor + aff
250. **Channel Islands Harbor, CA tides** — NOAA `9411065` (Port Hueneme, 2.5km) · sponsor + aff
251. **Chula Vista, CA tides** — NOAA `9410135` (South San Diego Bay, 1.2km) · current `PCT0116` (3.5km) · sponsor + aff
252. **Huntington Harbour, CA tides** — NOAA `9410678` (Long Beach Fire Boat Pier, 13.8km) · current `lb0101` (10.9km) · sponsor + aff
253. **Mission Bay (San Diego), CA tides** — NOAA `9410196` (Mission Bay, Campland, 3.0km) · current `PCT0056` (6.8km) · fleet + sponsor + aff
254. **National City, CA tides** — NOAA `9410152` (National City, San Diego Bay, 0.6km) · current `PCT0111` (1.0km) · sponsor + aff
255. **Newport Beach / Balboa, CA tides** — NOAA `9410583` (Balboa Pier, Newport Beach, 2.5km) · current `lb0101` (27.2km) · sponsor + aff
256. **Oceanside, CA tides** — NOAA `9410230` (La Jolla (Scripps Institution Wharf), 40.4km) · sponsor + aff
257. **Port Hueneme, CA tides** — NOAA `9411065` (Port Hueneme, 0.7km) · sponsor + aff
258. **Port San Luis / Avila, CA tides** — NOAA `9412110` (PORT SAN LUIS, 0.8km) · sponsor + aff
259. **Redondo Beach, CA tides** — NOAA `9410738` (King Harbor, Santa Monica Bay, 0.3km) · current `lb0101` (23.9km) · sponsor + aff
260. **Santa Monica, CA tides** — NOAA `9410840` (Santa Monica, Municipal Pier, 0.0km) · sponsor + aff
261. **Two Harbors (Catalina), CA tides** — NOAA `9410092` (Catalina Harbor, Santa Catalina Island, 1.0km) · sponsor + aff
262. **Wilmington CA, CA tides** — NOAA `9410680` (Long Beach, Terminal Island, 4.4km) · current `lb0101` (9.7km) · sponsor + aff

---

## Phase 22 — CA major ports fleet index

263. **CA major ports fleet index** — LA/LB/Oakland/SF/SD cross-links · fleet

---

## Phase 23 — British Columbia (CHS IWLS / tides.gc.ca)

Use CHS IWLS station codes (verified 2026-11-05 via `api-iwls.dfo-mpo.gc.ca`).
Do **not** use NOAA for these pages. Cite tides.gc.ca / DFO; build a BC generator later.

---

## Phase 23a — BC South Coast & Vancouver Island

264. **Vancouver, BC tides** — CHS `07735` (Vancouver, 0.9km) · fleet + sponsor + aff *(also Phase 1 hub)*
265. **Victoria, BC tides** — CHS `07120` (Victoria Harbour, 0.3km) · sponsor + aff *(also Phase 1 hub)*
266. **Nanaimo, BC tides** — CHS `07917` (Nanaimo Harbour, 1.2km) · sponsor + aff
267. **Tofino, BC tides** — CHS `08615` (Tofino, 0.5km) · sponsor + aff
268. **Campbell River, BC tides** — CHS `08074` (Campbell River, 1.0km) · sponsor + aff
269. **Bamfield, BC tides** — CHS `08545` (Bamfield, 0.0km) · sponsor + aff
270. **Chemainus, BC tides** — CHS `07455` (Chemainus, 0.4km) · sponsor + aff
271. **Comox, BC tides** — CHS `07965` (Comox, 0.3km) · sponsor + aff
272. **Courtenay, BC tides** — CHS `07965` (Comox, 5.2km) · sponsor + aff
273. **Cowichan Bay, BC tides** — CHS `07310` (Cowichan Bay, 0.1km) · sponsor + aff
274. **Crofton, BC tides** — CHS `07450` (Crofton, 0.5km) · sponsor + aff
275. **False Creek (Vancouver), BC tides** — CHS `07707` (Kitsilano, 0.7km) · fleet + sponsor + aff
276. **Fanny Bay, BC tides** — CHS `07955` (Denman Island, 4.9km) · sponsor + aff
277. **Fulford Harbour (Salt Spring), BC tides** — CHS `07330` (Fulford Harbour, 0.1km) · sponsor + aff
278. **Gibsons, BC tides** — CHS `07820` (Gibsons, 0.2km) · sponsor + aff
279. **Ladner / Delta, BC tides** — CHS `07609` (Deas Basin, 3.8km) · sponsor + aff
280. **Ladysmith, BC tides** — CHS `07460` (Ladysmith, 0.7km) · sponsor + aff
281. **Lund, BC tides** — CHS `07885` (Lund, 0.5km) · sponsor + aff
282. **Port Alberni, BC tides** — CHS `08575` (Port Alberni, 1.1km) · sponsor + aff
283. **Powell River, BC tides** — CHS `07880` (Powell River, 4.0km) · sponsor + aff
284. **Sechelt / Secret Cove, BC tides** — CHS `07830` (Halfmoon Bay, 4.4km) · sponsor + aff
285. **Sidney, BC tides** — CHS `07260` (Sidney, 0.5km) · sponsor + aff
286. **Sooke, BC tides** — CHS `07020` (Sooke, 0.7km) · sponsor + aff
287. **Squamish, BC tides** — CHS `07811` (Squamish Inner, 0.7km) · sponsor + aff
288. **Steveston / Richmond, BC tides** — CHS `07607` (Steveston, 0.5km) · sponsor + aff
289. **Tsehum / Shoal Harbour, BC tides** — CHS `07270` (Swartz Bay, 2.2km) · sponsor + aff
290. **Ucluelet, BC tides** — CHS `08595` (Ucluelet, 0.8km) · sponsor + aff
291. **Vesuvius Bay, BC tides** — CHS `07450` (Crofton, 5.1km) · sponsor + aff

---

## Phase 23b — BC Central Coast & North Island

292. **Port Hardy, BC tides** — CHS `08408` (Port Hardy, 0.6km) · sponsor + aff
293. **Alert Bay, BC tides** — CHS `08280` (Alert Bay, 0.0km) · sponsor + aff
294. **Bella Bella, BC tides** — CHS `08976` (Bella Bella, 0.1km) · sponsor + aff
295. **Bella Coola, BC tides** — CHS `08937` (Bella Coola, 2.5km) · sponsor + aff
296. **Klemtu, BC tides** — CHS `09035` (Klemtu, 0.1km) · sponsor + aff
297. **Port Alice, BC tides** — CHS `08751` (Port Alice South, 1.7km) · sponsor + aff
298. **Port McNeill, BC tides** — CHS `08290` (Port McNeill, 0.9km) · sponsor + aff

---

## Phase 23c — BC North Coast & Haida Gwaii

299. **Prince Rupert, BC tides** — CHS `09354` (Prince Rupert, 0.3km) · fleet + sponsor + aff *(also Phase 1 hub)*
300. **Kitimat, BC tides** — CHS `09140` (Kitimat, 1.3km) · fleet + sponsor + aff
301. **Stewart, BC tides** — CHS `09475` (Stewart, 2.7km) · sponsor + aff
302. **Masset, BC tides** — CHS `09910` (Masset, 0.6km) · sponsor + aff
303. **Daajing Giids (Queen Charlotte), BC tides** — CHS `09850` (Daajing Giids, 0.4km) · sponsor + aff
304. **Hartley Bay, BC tides** — CHS `09130` (Hartley Bay, 0.2km) · sponsor + aff
305. **Kitkatla, BC tides** — CHS `09242` (Kitkatla, 4.8km) · sponsor + aff
306. **Oona River, BC tides** — CHS `09250` (Seabreeze Point, 5.6km) · sponsor + aff
307. **Port Edward, BC tides** — CHS `09342` (Port Edward, 0.4km) · sponsor + aff
308. **Sandspit, BC tides** — CHS `09808` (Shingle Bay, 0.5km) · sponsor + aff
309. **Skidegate, BC tides** — CHS `09850` (Daajing Giids, 5.5km) · sponsor + aff

---

## Phase 24 — BC harbors & Inside Passage

310. **BC Inside Passage fleet planning hub** — multi-station CHS index · fleet
311. **BC harbors & fuel docks shortlist** — published port authority / DFO SCH pages · sponsor + fleet

---

## Phase 25 — Cross-coast commercial / fleet products (revenue scale)

312. **West Coast company-vessel port checklist template** — links to customs/port pages · fleet
313. **Multi-port tide week planner (AK→CA→BC)** — static table from ports.csv stations · fleet
314. **Affiliate gear hub — foul weather, PFDs, electronics** — Amazon/West Marine style · aff
315. **Marine insurance / surveyor directory (links only)** — published listings · fleet + sponsor
316. **Ship chandler & provisioning shortlist by region** — published · fleet + sponsor

---

## Notes for nightly ship

- Prefer Phase 1 hub tide pages early (Dutch Harbor, Kodiak, Anchorage, Seattle,
  major CA/OR). Then fill regional phases; interleave harbor/fleet pages (Phases
  3/5/7/9/…) once traffic exists.
- Never invent heights, openers, bag limits, harbor fees, or station IDs — link
  official pages. If `ports.csv` says `UNKNOWN`, research before shipping.
- Monetization: soft affiliate on gear/safety pages; local sponsor blocks only after
  the page is live and pitches are user-approved; fleet hubs are B2B lead pages.
- BC pages need a separate CHS fetch path; do not force NOAA station ids onto BC.
- Source lists used for `ports.csv`: Alaska DOT&PF Harbors (May 2018); Washington
  Public Ports Association; Oregon Public Ports Association / Blue Book; California
  coastal public harbors (Coast Pilot / harbor districts / CAHBMPC); DFO Small Craft
  Harbours & major BC port authorities. Matched to NOAA CO-OPS / CHS IWLS by
  haversine nearest station (tide ≤80 km, current ≤40 km).


- 2026-11-06 nightly: no new port shipped — Seward draft (/workspace/se-alaska-tides-drafts/seward/) still awaiting Jason OK via Mogul. Refreshed live pages instead: 8-day NOAA tide tables from Nov 7, latest NWS zone forecasts (PKZ034/738/771), NDBC obs (CDEA2, DPXA2; KDAA2 realtime file 404). Script: tools/refresh_live_pages.py.
- 2026-11-07 nightly: no new tide-port shipped — Seward draft still awaiting Jason OK via Mogul (Anchorage and seafood-processor pack remain draft/hold). Added live-ports harbor/fuel/haul-out directory; deepened Kodiak/Petersburg/Dutch Harbor/Unalaska ashore listings (hospital, grocery, pharmacy, USPS, airports) from official sources; added Petersburg FAA PAPG webcam; added published harbormaster emails; refreshed NOAA tide tables and NWS/NDBC weather on all four live port pages.
- 2026-11-08 nightly: shipped Homer, AK tides (NOAA 9455558, Coal Point / Kachemak Bay) at pages/homer-tides.html — NWS PKZ741 Kachemak Bay + PKZ742 Cook Inlet Kalgin Island to Point Bede, NDBC HMSA2/46108/FILA2, three free webcam links, five news links, 45 verified directory rows (incl. 4 seafood processors/buyers), Historic+Current photo strip (USFWS 1964 PD + CC BY 2.0 2011) and three original Homer SVGs. Homer added to harbor/fuel/haul-out directory and cross-port links. refresh_live_pages.py now supports multi-zone/multi-buoy ports and includes Homer; Kodiak gained KGXA2 (Gull Island) obs since KDAA2 has no met data. Seward, Anchorage, and seafood-processor pack remain draft/hold (not pushed).
- 2026-11-09 nightly: shipped Valdez, AK tides (NOAA 9454240, Port Valdez) at pages/valdez-tides.html — NWS PKZ720 Port of Valdez + PKZ721 Valdez Narrows + PKZ722 Valdez Arm, NDBC VDZA2/46060/46061, City of Valdez YouTube harbor cams + FAA PAVD cam, four news links (Valdez Star domain is no longer a news site — excluded), 34 verified directory rows (incl. Silver Bay Valdez North/South, Easy Freeze, Fish Central processing), Historic+Current photo strip (NARA DOCUMERICA 1974 PD + CC BY-SA 2.0 2009) and three original Valdez SVGs. Valdez added to the harbor/fuel/haul-out directory and cross-port links. Seward, Anchorage, and seafood-processor pack remain draft/hold (not pushed).
- 2026-11-10 nightly: shipped Whittier, AK tides (NOAA 9454949, Passage Canal) at pages/whittier-tides.html — NWS PKZ723 Passage Canal + PKZ724 Northwest PWS + PKZ726 Southwest PWS, NDBC WIXA2/PPXA2/46081, four free webcam links (Borealis Broadband harbor cam, PWS Salt 360 cam, Cliffside Marina PTZ, FAA PAWR), DOT&PF tunnel/harbor/Barry Arm/AMHS/rail notes as links, six news links (turnagaintimes.com and glaciercitygazette.com are no longer news sites — excluded), 35 verified directory rows (incl. Great Whittier LLC salmon plant and Fee's Custom Seafoods), Historic+Current photo strip (USACE/NARA 1964 PD + USFS 2023 PD) and three original Whittier SVGs. Whittier added to the harbor/fuel/haul-out directory and cross-port links. Seward, Anchorage, and seafood-processor pack remain draft/hold (not pushed).
- 2026-11-11 nightly: shipped Kenai, AK tides (NOAA 9455742, Kenai City Pier) at pages/kenai-tides.html — NWS PKZ740 Cook Inlet North of Kalgin Island + PKZ742 Cook Inlet Kalgin Island to Point Bede, NDBC KNXA2/NKTA2/46108, City of Kenai City Dock launch/Dock Road/parking cams + city dipnet-cam page + FAA PAEN, seven news links (Redoubt Reporter blog is on hiatus since 2016 and ksrm.com did not resolve — excluded; Radio Kenai used for KSRM news), 40 verified directory rows (37 businesses/facilities, incl. Pacific Star Seafoods/E&E, Inlet Fish Producers/NPSI, Rogue Wave Processing, Peninsula Processing & Smokehouse, Custom Seafoods), Historic+Current photo strip (UW Libraries Libby cannery 1912–21 PD + USFS 2023 dipnet PD) and three original Kenai SVGs. Kenai added to the harbor/fuel/haul-out directory and cross-port links. Kodiak directory deepened with 17 verified rows from the Kodiak Chamber member directory and brand pages (towing, electronics, nets, hydraulics, engines, lodging, restaurants, groceries, liquor, rental cars; no seafood rows — Kodiak seafood stays in the held pack). refresh_live_pages.py now includes Kenai and prints 0.0 instead of -0.0. Seward, Anchorage, and seafood-processor pack remain draft/hold (not pushed).
- 2026-11-13 nightly: shipped Juneau, AK tides (NOAA 9452210, Gastineau Channel) at pages/juneau-tides.html — NWS PKZ031 Stephens Passage + PKZ013 Southern Lynn Canal (Gastineau Channel itself is outside any NWS zone polygon), NDBC JNEA2/PTLA2/SCXA2, four FAA WeatherCams links (Juneau Tram, Douglas Island, Lena Point, PAJN), six news links (juneautimes.com not used — unverified aggregator), 78 directory rows (73 unique businesses/facilities incl. Taku Fisheries, Alaska Glacier Seafoods, Jerry's Meats & Seafoods, Alaska Seafood Company, Horst's, Northern Keta, JC Processing), Juneau-Douglas bridge clearance callout (CBJ 51 ft @ MHW / 65.6 ft @ 0.0 ft), Historic+Current photo strip (Winter & Pond 1890s PD + Aurora Harbor 2009 CC BY-SA 2.0) and three original Juneau SVGs. Rocky's Marine Service (on CBJ list) intentionally excluded per Jason. Juneau added to harbor/fuel/haul-out directory, index (SE Alaska region), and cross-port links. Petersburg directory deepened with 16 rows (Petersburg Chamber member directory + Borough marine services list; no seafood rows — seafood pack still held). NOAA chart viewer button added to Dutch Harbor, Unalaska, Kodiak, Petersburg. refresh_live_pages.py now includes Juneau. Seward, Anchorage, and seafood-processor pack remain draft/hold (not pushed).
- 2026-11-14 nightly: shipped Ketchikan, AK tides (NOAA 9450460, Tongass Narrows) at pages/ketchikan-tides.html — NWS PKZ036 Clarence Strait (contains Tongass Narrows) + PKZ641 Dixon Entrance to Cape Decision out to 15 NM (old PKZ041 text product is frozen at 2023 — zones renumbered), NDBC KECA2/GIXA2/MRYA2, four FAA WeatherCams links (PAKT, Point Higgins, Clover Pass, Twin Island; KPU webcam noted as offline/rebuilding), four news links (ktkn.com for sale, ketchikanradio.com redirects to an unrelated site, sitnews.us returning server errors — all excluded tonight), 99 directory rows from the City of Ketchikan harbor booklet/pages + ADF&G/NOAA processor lists (7 seafood processors: Silver Bay, E.C. Phillips, Alaska General Seafoods, Gateway Seafood & Smokehouse, Ketchikan Sam's, RS Seafood Trading, Fish From Trish; Trident excluded — sold plant to Silver Bay 2024; Vigor excluded — JAG Ketchikan runs the AIDEA shipyard since 2025), Tongass Narrows 7-knot / grid / Customs callout, Historic+Current photo strip (Cobb 1911 city float PD + USFS 2024 PD) and three original Ketchikan SVGs. Ketchikan added to harbor/fuel/haul-out directory, index (SE Alaska region), cross-port links, and refresh_live_pages.py (which now raises on stale/expired NWS products). Unalaska + Dutch Harbor directories deepened (+35 rows each) from the City of Unalaska business directory (no seafood rows — pack still held). Fixed absolute "/" links to ../index.html on port pages. Seward, Anchorage, and seafood-processor pack remain draft/hold (not pushed).
- 2026-11-15 nightly: shipped Sitka, AK tides (NOAA 9451600, Sitka Sound) at pages/sitka-tides.html — NWS PKZ642 Cape Decision to Cape Edgecumbe (contains the station per api.weather.gov) + PKZ643 Cape Edgecumbe to Cape Spencer, NDBC ITKA2/SHXA2/46084, FAA WeatherCams PASI (site 253) + EarthCam Sitka Cam + Sitka.com Crescent Harbor page (same EarthCam stream), five news links (Daily Sitka Sentinel, KCAW Raven Radio — site behind a Sucuri browser check but active, KTOO, Alaska Beacon, Alaska Public Media), 84 directory rows from the CBS Harbor Dept, Highmark shipyard vendor list, Sitka Chamber directory, SEDA Sitka Marine Industries (only where corroborated) and ADF&G/NOAA processor lists (8 seafood processors: SPC, Sitka Sound Seafoods/NPS, Silver Bay, Catch Sitka, Louie's, Bluewater, Alaskan Family Seafoods, Sitka Salmon Shares), outer-coast/tide/grid/haul-out/arrival callout, Historic+Current photo strip (UW brailing herring c.1930 PD + Joe Mabel 2023 Crescent Harbor CC BY-SA 4.0) and three original Sitka SVGs. Excluded: sitkasoundsciencecenter.org (parked domain; real site is sitkascience.org), Halibut Point Marine boatyard (closed 2022), SEDA-only stale rows (Murray Pacific → now LFS; True Value → now Ace). Sitka added to harbor/fuel/haul-out directory, index (SE Alaska region), cross-port links, and refresh_live_pages.py. Valdez directory deepened (+14 rows). Fixed a duplicated/nested h2 in the Ketchikan callout. Seward, Anchorage, and seafood-processor pack remain draft/hold (not pushed).
- 2026-11-17 nightly: shipped Prince William Sound ports overview at pages/prince-william-sound-tides.html — 8-day hi/lo tables for five NOAA stations side by side (Whittier 9454949, Valdez 9454240, Cordova 9454050, Busby Island/Tatitlek 9454374, Sawmill Bay/Chenega Bay 9454764), all nine NWS zones (PKZ720–726 inside, PKZ711/PKZ710 outside), seven NDBC obs, port comparison table, Sound-wide webcam/news/official links, 64-row marine directory (12 seafood processors) from the three port directories, Historic+Current photos (Wilse c.1900 PD + Cart5819 2007 PD) and three original PWS SVGs. Linked from index (Southcentral region + directory list) and the Whittier/Valdez/Cordova pages. Fixed dead ADF&G PWS link on Cordova (commercialbyareaprincewilliamsound.main → commercialbyareapws.main). Homer directory deepened +28 (HMTA member directory; OBI/Icicle Homer row skipped — current status unverified). Refreshed all 13 live ports. Seward, Anchorage, and seafood-processor pack remain draft/hold (not pushed).
- 2026-11-18 nightly: shipped Yakutat, AK tides (NOAA 9453220, Yakutat Bay) at pages/yakutat-tides.html — NWS PKZ053 Yakutat Bay + PKZ651 Cape Fairweather to Icy Cape + PKZ652 Icy Cape to Cape Suckling, NDBC YATA2/46083/46082 (46082 stale → shown unavailable; refresh now hides obs older than 24 h), FAA Yakutat (site 7) + Cape Yakataga (site 271) cams, six news links, 43-row directory incl. 6 seafood processors; Yakutat added to haul-out directory, index, sitemap, pages.json and cross-linked from all ports (context lines on Sitka/Juneau/Cordova); deepened Petersburg directory 32→43; nightly refresh of 14 ports + PWS overview. Excluded: yakutatcoastalairlines.com (re-registered/parked at Namecheap), hictours.com (now an unrelated Brazilian site), icybaylodge.com (placeholder "Your Site Title" page), alaskanews.com (AI-written aggregator, not a local outlet), chamber placeholder phone 907-784-3836.
- 2026-11-19 nightly: shipped Skagway, AK tides (NOAA 9452400, Taiya Inlet) at pages/skagway-tides.html — NWS PKZ012 Northern Lynn Canal + PKZ013 Southern Lynn Canal, NDBC SKTA2/SKXA2/SKDA2/HAXA2 (all fresh), FAA WeatherCams Skagway (125), Eldred Rock (248), Haines (419) all fresh ~9:15 PM AKST; WP&YR port webcam image stale since Aug 2026 → not listed; 41-row directory (0 seafood processors — none listed for Skagway by ADF&G/NOAA); excluded skagwayhardware.com (for sale, HugeDomains) and skagwaytimes.com (affiliate cruise-guide site, not local news); no links for smokehousealaska.com / skagwayspiritsdistillery.com / sourdoughcarrentals.com (no response) or atthewhitehouse.com (blank bot-check). Added Skagway to refresh PORTS, haul-out directory, index, sitemap, pages.json, cross-links on all ports + PWS builder. Deepened Whittier directory 35→41. Nightly refresh of 15 ports + PWS overview.
- 2026-11-20 nightly: shipped Haines, AK tides (NOAA 9452435, Haines Inlet) at pages/haines-tides.html — NWS PKZ012 Northern Lynn Canal + PKZ013 Southern Lynn Canal (no active alerts at fetch), NDBC HAXA2/ERXA2/SKXA2 (all fresh), FAA WeatherCams Haines (419), Eldred Rock (248), Skagway (125) linked; 46-row directory incl. 2 seafood processors (Haines Packing Co., DeJon Delights); excluded ifishhainesalaska.com (no DNS/500), moosehornllc.com (no response), canalmarinecompany.com link (Cloudflare bot-check only; business kept without link), alaskafieldguide.com charter listings (aggregator, not used); original Haines SVGs (Portage Cove mast, eagle tide marker, Eldred Rock light) + Hegg 1898 PD + Leggett 2018 CC BY 4.0 photos; Haines added to haul-out directory, index, sitemap, pages.json, cross-links from all ports + PWS builder, refresh PORTS; Kenai directory +13 (40 → 53); nightly refresh of 16 ports + PWS overview (KDAA2 and 46082 stale → unavailable).
- 2026-11-22 nightly: shipped Elfin Cove, AK tides (NOAA 9452634, Port Althorp, reference station) at pages/elfin-cove-tides.html — NWS PKZ022 Cross Sound (SCA tonight + Monday at fetch) + PKZ643 Cape Edgecumbe to Cape Spencer + PKZ021 Icy Strait, NDBC ELFA2 (water temp only)/GEXA2/CSXA2/46083 (all fresh), FAA WeatherCams Cape Spencer (267), Pelican (172, in maintenance), Gustavus Dock (232) linked; 28-row directory incl. 3 seafood processors (Elfin Cove Fish Co.; Pelican's Highliner Lodge Fish House and Yakobi Fisheries); excluded elfincovecommunity.com (parked), covelodge.com (for sale), elfincove.com (redirect/500), tanaku.com, innerharborlodge.com, hobbitholealaska.com, icystraitadventures.com, icystrait.com (no response), harrisair.com (maintenance shop, no Elfin Cove service); original Elfin Cove SVGs (boardwalk/floatplane mast, Gunk Hole tide marker, Cape Spencer light) + Scudder 1944 FWS PD + Beebe 2008 CC BY 2.0 photos; Elfin Cove added to haul-out directory, index, sitemap, pages.json, cross-links from all ports + PWS builder, refresh PORTS; Juneau directory +7 (78 → 85); nightly refresh of 17 ports + PWS overview (KDAA2 and 46082 stale → unavailable).
- 2026-11-23 nightly: shipped Pelican, AK tides (NOAA 9452611, Pelican Harbor, Lisianski Inlet, reference station) at pages/pelican-tides.html — NWS PKZ022 Cross Sound (SCA through Tuesday at fetch) + PKZ643 Cape Edgecumbe to Cape Spencer (SCA through late Tuesday night, seas to 13 ft), NDBC PEXA2/GEXA2/CSXA2/46083 (all fresh), FAA WeatherCams Pelican (172, still in maintenance) + Cape Spencer (267) linked; 28-row directory incl. 3 seafood processors (Yakobi Fisheries, Highliner Lodge Fish House/Indigo Fisheries, Elfin Cove Fish Co.), City of Pelican harbor/fuel/ice/laundry/showers, Highliner Express catamaran, AMHS dates; excluded pelicaninnfishing.com (500 / apparel shop), sgtprestonslodge.com (no response); original Pelican SVGs (Lisianski Inlet mast, tidal-grid tide marker, king salmon & flasher) + Gillfoto c.1996 and Kelsey Breseman 2019 CC BY-SA 4.0 photos; Pelican added to haul-out directory, index, sitemap, pages.json, cross-links from all ports + PWS builder, refresh PORTS (+PEXA2 label); Elfin Cove now links the Pelican page; Skagway directory +4 (41 → 45); nightly refresh of 18 ports + PWS overview (KDAA2 and 46082 stale → unavailable).
- 2026-11-24 nightly: shipped Hoonah, AK tides (NOAA 9452438, Hoonah, Port Fredrick, reference station) at pages/hoonah-tides.html — NWS PKZ021 Icy Strait + PKZ032 Northern Chatham Strait (no alerts in either at fetch; callout notes Cross Sound and Southern Lynn Canal SCAs), NDBC RIXA2/GUXA2/NKXA2 (all fresh; RIXA2 N 36 kt G45 at 9:02 PM), FAA WeatherCams Hoonah (418) + Gustavus Dock (232), five news links, 33-row directory incl. Hoonah Cold Storage (ADF&G F9173) + Smokey's Fish Co. (small smoked-fish shop); original Hoonah SVGs (Port Frederick mast, Travelift marker, humpback fluke) + PD 1917 Cobb cannery photo + CC0 2012 Spragg harbor photo; Hoonah added to haul-out directory, index, sitemap, pages.json, refresh PORTS, cross-links on all ports + PWS builder; deepened Cordova directory 47 → 55 (+8: city tidal grids, Shoreside propane, AML Cordova, CDV airport, Bear Country Lodge, Serenity Adventures ×2, Andersen Island Lodge charters; harbor email added); J.L. Miller email-only sign-off added to Pelican and Elfin Cove directory notes; nightly refresh of 19 ports + PWS overview; KDAA2 and 46082 still stale.
- 2026-11-25 nightly: shipped Gustavus, AK tides (NOAA 9452534, Bartlett Cove, Glacier Bay, reference station) at pages/gustavus-tides.html — NWS PKZ011 Glacier Bay + PKZ021 Icy Strait (no alerts in either at fetch; callout notes Cross Sound SCA this evening and Southern Lynn Canal SCA through Thursday), NDBC GUXA2/RIXA2/CSXA2 (all fresh; RIXA2 N 26 kt G33 at 9:02 PM), FAA WeatherCams Gustavus Dock (232) + Gustavus (434), six news links, 42-row directory incl. Gustavus Packing Co. (ADF&G F14938, the only processor); original Gustavus SVGs + PD 1899 Curtis steamer Elder photo + PD NPS aerial; Gustavus added to haul-out directory, index, sitemap, pages.json, refresh PORTS, cross-links on all ports + PWS builder; deepened Yakutat directory 43 → 48 (+5); nightly refresh of 20 ports + new Gustavus + PWS overview; KDAA2 and 46082 still stale.
- 2026-11-26 nightly: shipped Tenakee Springs, AK tides (NOAA 9452386, Tenakee, reference station) at pages/tenakee-springs-tides.html — NWS PKZ032 Northern Chatham Strait + PKZ033 Southern Chatham Strait (no alerts in PKZ032/033/021/013 at fetch), NDBC TKEA2/PCXA2/RIXA2 (all fresh), FAA WeatherCams Tenakee Springs (166) + Hoonah (418) + Angoon (251, east cam in maintenance), six news links, 24-row directory (0 processors in town; nearest Hoonah Cold Storage, HMIC haul-out and SEARHC Hoonah listed); excluded tenakeehotspringslodge.com (no response) and moosehornllc.com (no response); fishingbearcharters.com forwards to fishingbearalaska.com (used that); original Tenakee SVGs + PD 1901 Blankenburg + CC BY-SA 4.0 Gillfoto photos; added to haul-out directory, index, sitemap, pages.json, refresh PORTS, cross-links on all ports + PWS builder; deepened Haines directory 46 → 51 (+5); nightly refresh of 21 ports + new Tenakee Springs + PWS overview; KDAA2 and 46082 still stale. NOAA raster chart 17320 (Tenakee Inlet) is canceled — the page links the ENC viewer only.
- Next up (near-term order): Seward (draft awaiting Jason OK) → Anchorage (draft awaiting Jason OK). Next fresh build without approvals: Angoon (#28, NOAA 9451895 Killisnoo), then an Icy Strait/Cross Sound + Chatham overview or Kake (#42). Tenakee Springs (#54) shipped 2026-11-26.
- 2026-11-27 nightly: shipped Angoon, AK tides (NOAA 9451895 Killisnoo, subordinate to Juneau) at pages/angoon-tides.html with a new Turn Point current table (NOAA PCT4106, refreshed by refresh_live_pages.py CURRENTS) — NWS PKZ032 + PKZ033 (no alerts in PKZ032/033/034/022 at fetch), NDBC PCXA2/PGXA2/TKEA2 (all fresh), FAA Angoon (251) + Kootzcam (link only) + Tenakee (166) cams, seven news links, 21-row directory (0 processors in town; 4 nearest plants in Sitka/Hoonah listed); cityofangoon.org blocks curl with mod_security (read via normal fetch); excluded sitkaseaglebayinn.com (no response/HTTP 500), Michael's Canteen and Eagle Espresso (no verifiable public source beyond map aggregators), alaskapublic.org/tag/angoon (404), kcaw.org/tag/angoon (redirect loop); Kootznahoo Inlet Lodge phone differs between City directory (907-738-3418, used) and other listings (907-788-3501); added to haul-out directory, index, sitemap, pages.json, refresh PORTS, cross-links on all ports + PWS builder; deepened Sitka directory 84 → 91 (+7: Totem Square Hotel, Longliner Lodge, Baranof Lodge, Southeast Resort, Tillie Paul Hostel, Southeast Sparks, Alaska Computer Center); Sitka Hotel phone in CSV (747-3288) vs Visit Sitka (738-3288) unresolved; nightly refresh of 22 ports + new Angoon + PWS overview; KDAA2 and 46082 still stale.
- Next up (near-term order): Seward (draft awaiting Jason OK) → Anchorage (draft awaiting Jason OK). Next fresh build without approvals: Icy Strait/Cross Sound + Chatham overview, then Kake (#42, NOAA 9451528).
- 2026-11-28 nightly: shipped Icy Strait, Cross Sound & Chatham Strait overview at pages/icy-strait-chatham-tides.html (six tide stations, four current stations incl. North Inian Pass 5.5 kt ebb Dec 6 and Turn Point 8.2 kt flood Nov 29 in the 8-day window; biggest 5-week drop Tenakee Springs 22.5 ft Dec 24; no advisory headline in PKZ643/022/021/011/032/033 at fetch; all 10 NDBC stations fresh); 114-row regional directory (6 processors); added to index (SE region line + card), sitemap, pages.json, cross-links on all 24 port pages + PWS builder, refresh_live_pages.py full runs; deepened Petersburg 43 → 49 (first processor rows); unlinked stale FAA Pelican cam (172) on Pelican and Elfin Cove pages; PWS builder now hides NDBC reports older than 24 h; nightly refresh of 23 ports + PWS overview + new overview; KDAA2 and 46082 still stale.
- Next up (near-term order): Seward (draft awaiting Jason OK) → Anchorage (draft awaiting Jason OK). Next fresh build without approvals: Kake (#42, NOAA 9451528), then Port Alexander (#50) / Baranof Warm Springs (#30).
- 2026-11-29 nightly: shipped Kake, AK tides (NOAA 9451528 Kake Harbor, Keku Strait, harmonic reference station) at pages/kake-tides.html with a new Rocky Pass current table (NOAA PCT3711 Devils Elbow, refreshed by refresh_live_pages.py CURRENTS) — NWS PKZ034 Frederick Sound + PKZ033 Southern Chatham Strait + PKZ035 Sumner Strait (no alerts at fetch), NDBC FFIA2/PGXA2/CDEA2 (all fresh), FAA Kake (site 4) + Petersburg (186) + Angoon (251) cams, seven news links, 22-row directory incl. 4 seafood processors (nearest ADF&G plants, Petersburg; no Kake plant on the 2026 map); excluded cityofkake.com (out-of-date lookalike of cityofkake.org), visitkake.com and waterfrontlodgekake.com (did not load); added Kake to haul-out directory, index, sitemap, pages.json, cross-links from all ports + PWS/Icy builders; deepened Hoonah directory (+5, 33 → 38); nightly refresh of 23 existing ports + PWS + Icy Strait/Chatham overviews (stale NDBC: KDAA2 Kodiak, 46082 Cape Suckling).
- Next up (near-term order): Seward (draft awaiting Jason OK) → Anchorage (draft awaiting Jason OK). Next fresh build without approvals: Port Alexander (#50, NOAA 9451054), then Baranof Warm Springs (#30, NOAA 9451625).
- 2026-11-30 nightly: shipped Port Alexander, AK tides (NOAA 9451054, harmonic reference station in the harbor) at pages/port-alexander-tides.html with a new Cape Ommaney current table (NOAA PCT4061, refreshed by refresh_live_pages.py CURRENTS) — NWS PKZ033 Southern Chatham Strait + PKZ642 Cape Decision to Cape Edgecumbe (Small Craft Advisory through late Tue night at fetch), NDBC PLXA2/CDEA2/46084 (all fresh), FAA Port Alexander (site 182) + Sitka (253) + Kake (4) cams, six news links, 19-row directory incl. 5 seafood processors (nearest Sitka plants; none in Port Alexander); fishermensinn.com is http-only (verified via WebFetch; box egress blocks http); added Port Alexander to haul-out directory, index, sitemap, pages.json, cross-links from all ports + PWS/Icy builders; deepened Craig directory (+5, 60 → 65); nightly refresh of 24 existing ports + PWS + Icy Strait/Chatham overviews (stale NDBC: KDAA2 Kodiak, 46082 Cape Suckling; FAA Pelican site 172 still in maintenance).
- Next up (near-term order): Seward (draft awaiting Jason OK) → Anchorage (draft awaiting Jason OK). Next fresh build without approvals: Baranof Warm Springs (#30, NOAA 9451625), then a Prince of Wales Island overview.
- 2026-12-01 nightly: shipped Baranof Warm Springs, AK tides (NOAA 9451625, harmonic reference station in Warm Spring Bay) at pages/baranof-warm-springs-tides.html with a new Point Gardner current table (NOAA PCT4081, refreshed by refresh_live_pages.py CURRENTS) — NWS PKZ032 Northern Chatham Strait + PKZ033 Southern Chatham Strait (no alerts at fetch; S/SE 30 kt Thu, PKZ032 gusts 40 kt Thu night), NDBC PGXA2/PCXA2/ITKA2 (all fresh), no FAA cam within ~17 NM (Sitka 253/Angoon 251/Kake 4 linked), five news links, 25-row directory (8 nearest-port seafood processors), 3 photos + 3 original SVGs; added to haul-out directory, index, sitemap, pages.json, ports.csv, cross-links from all ports + PWS/Icy builders; deepened Wrangell directory (+6, 80→86); nightly refresh of 26 ports + PWS + Icy Strait/Chatham overviews (KDAA2 and 46082 stale).
- Next up (near-term order): Seward (draft awaiting Jason OK) → Anchorage (draft awaiting Jason OK). Next fresh build without approvals: a Prince of Wales Island overview (Klawock/Hydaburg/Thorne Bay), then Point Baker/Port Protection (#49/#51, NOAA 9451095).
- 2026-12-02 nightly: shipped Prince of Wales Island overview at pages/prince-of-wales-island-tides.html (new builder tools/build_pow_overview.py wired into refresh_live_pages.py) — nine NOAA tide stations, six current stations (Helm Rock 3.5 kt ebb strongest; SEA0606 Port Protection weak/variable), NWS PKZ641/PKZ036/PKZ035 (Small Craft Advisories in all three at fetch), NDBC CRGA2/46145/46205/SPXA2/CDEA2 (all fresh), six FAA cams (Kasaan 187 and Coffman Cove 247 stale, unlinked), seven news links (KRBD POW/Hydaburg/Thorne Bay/Kasaan tags, Ketchikan Daily News, POW Chamber, Tongass NF), 81-row island directory incl. 10 seafood processors, Kasaan 1912 Thwaites (PD) + Thorne Bay USFS (PD) photos + 3 original SVGs; biggest five-week drop Coffman Cove 23.9 ft (Dec 24) vs Craig 15.2 ft; who-sells-fuel table (Craig, Thorne Bay, Kasaan by schedule, Port Protection + Point Baker seasonal; none verified at Klawock/Hydaburg/Hollis/Coffman Cove/Naukati). Added POW section to haul-out directory, index, sitemap, pages.json, cross-links from all ports + PWS/Icy builders; deepened Craig directory (+12 road-system island rows, 65->77) and seeded 4 prince-of-wales rows (Point Baker/Port Protection); removed dead craigsshipyardservices.com link; nightly refresh of 26 ports + PWS + Icy Strait/Chatham overviews.
- Next up (near-term order): Seward (draft awaiting Jason OK) → Anchorage (draft awaiting Jason OK). Next fresh build without approvals: Point Baker/Port Protection (#49/#51, NOAA 9451095), then Thorne Bay or Hydaburg.
- 2026-12-03 nightly: shipped Point Baker & Port Protection tides at pages/point-baker-port-protection-tides.html — NOAA 9451095 + SEA0604 Helm Rock currents (bin 12), NWS PKZ035/PKZ036 (both under Small Craft Advisory at fetch), NDBC CDEA2/WGXA2, 36-row directory (8 nearest processors), 7 verified news links; deepened Cordova 55→59; refreshed 30 port pages + PWS, Icy Strait/Chatham and POW overviews; excluded pointbaker.com (for sale) and cordovarose.com (gambling).
- Next up (near-term order): Seward (draft awaiting Jason OK) → Anchorage (draft awaiting Jason OK). Next fresh build without approvals: Thorne Bay (#55, NOAA 9450625), then Hydaburg (#40, 9450364).
- 2026-12-04 nightly: shipped Thorne Bay, AK tides at pages/thorne-bay-tides.html — NOAA 9450625 Lindeman Cove + PCT3026 Narrow Point currents, NWS PKZ036/PKZ035 (Gale Warning PKZ036 late Fri–Sat, SCA PKZ035, Wind Advisory AKZ328 at fetch), NDBC SPXA2/GIXA2/CRGA2 (all fresh), FAA Thorne Bay 1110 + Harris River Pass 250 + Whale Pass 1113 + Klawock 25 cams, 7 news links, 43-row directory (9 nearest processors); deepened Gustavus 42→47; refreshed 27 existing ports + new Thorne Bay + PWS, Icy Strait/Chatham and POW overviews (stale NDBC: KDAA2 Kodiak, 46082 Cape Suckling). Rechecks: nlsmokeries.com loads over http (WebFetch; box egress blocks plain http, so curl shows 500) — kept; FAA Wrangell site 73 still in maintenance, North cam stale since Oct 28 but NE/E/NW fresh — kept link (page already lists only NE/E/NW), check date updated. Excluded: Thorne Bay Hardware (map/Facebook-only), equinoxair.com (no load; Equinox Air listed via Chamber), Alaska by Sea (now Klawock-based), fishalaskacharters.com + glacierbayfishing.com (casino spam), gustavusalaskafishing.com (500).
- Next up (near-term order): Seward (draft awaiting Jason OK) → Anchorage (draft awaiting Jason OK). Next fresh build without approvals: Hydaburg (#40, NOAA 9450364), then Coffman Cove (#32, 9450906).
- 2026-12-05 nightly: shipped Hydaburg, AK tides at pages/hydaburg-tides.html — NOAA 9450364 + PCT3256 Sukkwan Narrows currents (week peak 1.6 kt ebb Tue Dec 8), NWS PKZ641/PKZ036 (Small Craft Advisories at fetch), NDBC CRGA2/46145/46205 (all fresh), FAA Hydaburg 104/Harris River Pass 250/Craig 159/Klawock 25 cams, 7 news links, 35-row directory (11 seafood processors, 1 local); deepened Craig 77→82; Hydaburg added to POW overview fuel table (summer-only fuel at City Pier per Coast Pilot) and haul-out directory; refreshed 29 port pages + PWS, Icy Strait/Chatham and POW overviews (stale NDBC: KDAA2 Kodiak, 46082 Cape Suckling). Excluded: hydaburgtribe.org (injected spam links), haidawildalaskaseafood.com (no load; listed via NOAA permit), cedarboughecotours.com (TLS failure; listed without link).
- Next up (near-term order): Seward (draft awaiting Jason OK) → Anchorage (draft awaiting Jason OK). Next fresh build without approvals: Coffman Cove (#32, NOAA 9450906), then Klawock (#44) or Hollis (#38, 9450544).
- 2026-12-06 nightly: shipped Coffman Cove, AK tides at pages/coffman-cove-tides.html — NOAA 9450906 + PCT3036 Lincoln Rock currents (week peak 1.9 kt ebb Tue Dec 8), NWS PKZ036/PKZ035 (Gale Warning PKZ036, SCA PKZ035 at fetch), NDBC SPXA2/WGXA2/CDEA2 (all fresh), FAA Whale Pass/Thorne Bay/Klawock/Level Island cams (Coffman Cove 247 stale since 2026-10-08, unlinked), 7 news links, 46-row directory (10 seafood processors, 1 local); deepened Thorne Bay 43→47; Coffman Cove added to POW overview port table + fuel table (R&R Fuel, call first) and haul-out directory; refreshed 30 port pages + PWS, Icy Strait/Chatham and POW overviews (stale NDBC: KDAA2 Kodiak, 46082 Cape Suckling). Listed without links: snowpasseafoods.com (HTTP 500), wetherbeeslodge.com (HTTP 500), coffmancoveak.com (no connection), seawindaviation.com (bot check). ccalaska.com 403s curl but loads via fetch.
- Next up (near-term order): Seward (draft awaiting Jason OK) → Anchorage (draft awaiting Jason OK). Next fresh build without approvals: Klawock (#44, NOAA 9450618), then Hollis (#38, 9450544) or Naukati Bay (#47, 9450817).
- 2026-12-07 nightly: shipped Klawock, AK tides at pages/klawock-tides.html — NOAA 9450618 Shinaku Inlet + SEA0901 Klawock Narrows currents (week peak 1.0 kt ebb Thu Dec 10), NWS PKZ641/PKZ036 (SCA PKZ641, Gale Warning PKZ036, High Wind Watch AKZ328 at fetch), NDBC CRGA2/46145/46205 (all fresh), FAA Klawock/Craig VWOS/Craig/Harris River Pass cams (all fresh), 7 news links, 54-row directory (9 seafood processors, 2 local); deepened Angoon 21→25; Klawock added to POW overview port + fuel tables (tide-table town names now link to all live POW pages) and haul-out directory; refreshed 31 port pages + PWS, Icy Strait/Chatham and POW overviews (stale NDBC: KDAA2, 46082). Not linked: klawocktribe.org (bot check), aplacetostayinak.com (no response), craigsshipyardservices.com (no response); fireweedlodge.com→alaskafishingkingsalmon.com and trophyinn.com→trophyinnalaska.com (linked new domains).
- Next up (near-term order): Seward (draft awaiting Jason OK) → Anchorage (draft awaiting Jason OK). Next fresh build without approvals: Hollis (#38, NOAA 9450544), then Naukati Bay (#47, 9450817).
- Next up (near-term order): Seward (draft awaiting Jason OK) → Anchorage (draft awaiting Jason OK). Next fresh build without approvals: Naukati Bay (#47, NOAA 9450817), then Kasaan (#43, NOAA 9450581).
- 2026-12-08 nightly: shipped Hollis, AK tides at pages/hollis-tides.html — NOAA 9450544 Hollis Anchorage (Kasaan Bay) + SEA0709 Happy Harbor, Kasaan Island currents (Dec peak 0.7 kt ebb Christmas Day), NWS PKZ036 (Gale Warning late tonight through Wednesday; High Wind Warning AKZ328 at fetch), NDBC SPXA2/GIXA2/WGXA2 (all fresh), FAA Harris River Pass/Twelve Mile Arm/Thorne Bay VWOS/Klawock cams (all fresh), 7 news links, 47-row directory (10 seafood processors, 1 local Hollis Bay Seafoods); deepened Whittier 41→45 (Southcentral/Anchorage path); Hollis added to POW overview port + fuel tables, haul-out directory, index, pages.json, sitemap, ports.csv, and cross-links from all port pages and overview builders. Seward/Anchorage drafts still not approved. Next: Naukati Bay (#47), then Kasaan (#43).
- Next up (near-term order): Seward (draft awaiting Jason OK) → Anchorage (draft awaiting Jason OK). Next fresh build without approvals: Kasaan (#43, NOAA 9450581), then Whale Pass (#56, NOAA 9450937).
- 2026-12-09 nightly: shipped Naukati Bay, AK tides at pages/naukati-bay-tides.html — NOAA 9450817 Tuxekan + PCT3456 Tuxekan Passage currents (Dec peak 1.4 kt flood Christmas night), NWS PKZ641 (Small Craft Advisory through late Thursday; SE gales to 45 kt Sat–Sun) + PKZ035, NDBC CRGA2/CDEA2/SPXA2 (all fresh), FAA Whale Pass/Edna Bay/Klawock/Craig VWOS cams (all fresh), 7 news links, 41-row directory (9 seafood processors, 5 local oyster farms); deepened Valdez 48→52; Naukati Bay linked from the POW overview port + fuel tables, haul-out directory, index, pages.json, sitemap, ports.csv, and cross-links from all port pages and overview builders; nightly refresh of 33 port pages + PWS/Icy/POW overviews (Kodiak KDAA2 and Yakutat 46082 obs >24 h old, shown as unavailable). Seward/Anchorage drafts still not approved. Next: Kasaan (#43), then Whale Pass (#56).
- 2026-12-10 nightly: shipped Kasaan, AK tides at pages/kasaan-tides.html — NOAA 9450581 Kasaan Bay + SEA0709 Happy Harbor, Kasaan Island currents (Dec peak 0.7 kt ebb Christmas Day), NWS PKZ036 (no headlines; SE gales to 45 kt Sat, storm force to 50 kt Tue), NDBC SPXA2/GIXA2/WGXA2 (all fresh), FAA Harris River Pass/Thorne Bay VWOS/Twelve Mile Arm/Klawock cams (all fresh; Kasaan 187 still in maintenance), 7 news links, 50-row directory (9 seafood processors, none local); deepened Kenai 53→58; Kasaan linked from the POW overview port + fuel tables (fuel wording updated to city 24/7 card-only page), haul-out directory, index, pages.json, sitemap, ports.csv, and cross-links from all port pages and overview builders; removed spam-injected Fish From Trish link (4 rows) and repointed dead Haines Borough links; nightly refresh of 34 port pages + PWS/Icy/POW overviews (Kodiak KDAA2 and Yakutat 46082 obs >24 h old, shown as unavailable). Seward/Anchorage drafts still not approved. Next: Whale Pass (#56), then Hyder (#41) or Kupreanof (#45).
- 2026-12-11 nightly: shipped Whale Pass, AK tides at pages/whale-pass-tides.html — NOAA 9450938 Thorne Island, Whale Passage (replaces ports.csv pick 9450937 El Capitan Passage, far side of the island) + PCT3161 Kashevarof Passage north-entrance currents (Dec peak 2.6 kt ebb Christmas Day; PCT3496 has no predictions), NWS PKZ036 (STORM WARNING THROUGH SATURDAY; SE storm force to 50 kt Tue–Wed), NDBC WGXA2/CDEA2/SPXA2 (all fresh), FAA Whale Pass VWOS/Level Island/Edna Bay/Thorne Bay VWOS cams (fresh; Edna Bay east cam out of order; Coffman Cove 247 still in maintenance), 8 news links, 43-row directory (10 seafood processors, none local); deepened Homer 73→78 (Homer Ocean Charters, SVT Health & Wellness Homer clinic, The Driftwood Inn, Homer Spit Campground, Salty Dawg Saloon); Whale Pass added to the POW overview (now ten stations, port + fuel rows), haul-out directory, index, pages.json, sitemap, ports.csv (station corrected), and cross-links from all port pages and overview builders; nightly refresh of 35 port pages + PWS/Icy/POW overviews (first run hit a transient NOAA KeyError, rerun clean; Kodiak KDAA2, Whittier 46081 and Yakutat 46082 obs >24 h old, shown as unavailable). Seward/Anchorage drafts still not approved. Next: Edna Bay (#34), then Kupreanof (#45); Hyder (#41) held for Jason (Stewart, BC access).
- 2026-12-13 nightly: shipped Auke Bay (Juneau), AK tides at pages/auke-bay-tides.html — NOAA 9452263 + SEA0818 Saginaw Channel currents (SEA0815 weak and variable), NWS PKZ031/PKZ013 (Gale Warning both), NDBC SRXA2/ABYA2/PTLA2 (all fresh), FAA Lena Point/Douglas Island/Juneau Tram/PAJN, 5 news links, 67-row directory (7 processors); deepened Dutch Harbor 43→50; refreshed all port pages + PWS, Icy Strait/Chatham and POW overviews. Not linked: squireslaundry.com (no response), bigjimscharters.com (403 bot check, link dropped on the Auke Bay copy only); The Hot Bite listed as permanently closed (excluded).
