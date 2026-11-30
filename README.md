# Payyanur Traffic Study — Railway Station ↔ Central Bazaar ↔ Perumba ↔ Kandoth

A ground-up traffic engineering study of Payyanur town (Kannur district, Kerala) to find practical, evidence-backed ways to reduce congestion on the corridor from the railway station to Kandoth and the Perumba bridge.

**Status:** Phase 0 complete (corridor defined, base map made). Phase 1 next.
**Started:** 30 Nov 2026

Every claim in this repo carries a label: **Verified fact** (with source), **Product/field observation**, **Inference**, **Hypothesis**, **Recommendation**, or **Unknown**.

---

## 1. The study corridor

![Annotated corridor map](map/payyanur_corridor_annotated.png)

| # | Point | Role in the network |
|---|---|---|
| 1 | Railway station (Kotti) | Trip generator: train arrivals create pickup/drop surges |
| 2 | Station approach junction | Approach road meets the MDR to Olavara/Kavvayi |
| 3 | Approach road meets Main Road | Start of the commercial strip |
| 4 | Central Bazaar junction | Main Road × Annur Road / South Bazaar road — likely the critical node |
| 5 | Old bus stand | Bus ingress/egress on Main Road |
| 6 | New bus stand | Bus ingress/egress on Main Road |
| 7 | Perumba junction | Main Road meets old NH66 |
| 8 | Perumba bridge (old NH66) | River crossing, single choke point on the highway |
| 9 | New 6-lane NH66 bridge (under construction) | Future bypass of the town |
| 10 | Kandoth | Northern end of the corridor on old NH66 |
| 11 | Town "Payyanur Bypass Road" meets NH66 | Internal link road — **not** the new NH66 bypass |

Map data © OpenStreetMap contributors (ODbL). Markers are hand-placed; points 8 and 9 are approximate. The base map without markers is in `map/payyanur_base_z16.png`.

---

## 2. What we know so far

- **Verified fact:** Payyanur municipality had 72,111 people at the 2011 Census and covers 54.63 km² with 46 wards. *Source: Wikipedia "Payyanur" infobox (citing Census 2011). To do: confirm from Census of India 2011 town tables directly.*
- **Verified fact:** The town has three bus terminals: KSRTC on the NH66 road, the Old Bus Stand and the New Bus Stand on Main Road. *Source: Wikipedia "Payyanur", Transport section.*
- **Verified fact:** The Main Road runs from Perumba in the east to the old post office in the west. *Source: same.*
- **Verified fact:** The new Payyanur bypass (NH66 six-laning) was under construction in October 2026, including a new bridge over the Perumba river with 110 m elevated approaches on each side. Authorities decided to open half of the bridge temporarily ahead of the Mandalakalam pilgrimage season, because of expected severe congestion and accidents on the Perumba stretch. *Source: Onmanorama, 4 Oct 2026, "Under-construction Payyanur bypass to open temporarily to ease expected traffic rush".*
- **Unknown:** Whether the temporary opening has actually happened, and on what date.
- **Unknown:** Any traffic counts, vehicle registration growth figures for Payyanur, accident data, or a municipal traffic plan. None found yet.
- **Inference:** Once through-traffic uses the new bypass, the old NH66 (Perumba–Kandoth) should carry mostly local traffic. Whether the town core improves depends on how much of today's jam is through-traffic vs. local trips, parking and bus stops. That split is exactly what we need to measure.

---

## 3. Study plan (phases)

### Phase 0 — Define the corridor ✅
Corridor, nodes and base map (this page).

### Phase 1 — Desk research (1 week)
Collect what already exists before going out to count.
- NHAI alignment and status of the Payyanur bypass (start/end points, interchanges, service roads, opening date).
- Payyanur Municipality: master plan / town plan, parking rules, any traffic advisory committee minutes.
- Kerala Police (Payyanur station / traffic unit): one-way orders, accident records for the corridor.
- Motor Vehicles Department: registrations at the Payyanur RTO/SRTO over the last 10 years (tests the "car population has grown a lot" claim).
- KSRTC and private bus timetables: buses per hour through Main Road and Perumba.
- Indian Roads Congress (IRC) codes we will use: IRC:106-1990 (capacity of urban roads, PCU factors), IRC:SP:41 (at-grade intersections), IRC:70 (traffic regulation in urban areas). *To verify: exact editions and table values before use.*

Output: `docs/sources.md` with every document, link and date.

**Satellite measurement:** open `map/payyanur_measurement_points.kml` in Google Earth Pro and follow [`docs/google-earth-guide.md`](docs/google-earth-guide.md). Record the numbers in `data/templates/google_earth_measurements.csv`.

### Phase 2 — Field data collection (2 weeks)
All counts on one normal weekday and one Saturday, plus one train-arrival peak.

| Survey | Where | How | Why |
|---|---|---|---|
| Classified traffic volume count | Mid-block between nodes 3–4, 4–7, 7–10 | Phone video, count later in 15-min bins by vehicle type | Volume vs. capacity |
| Turning movement count | Nodes 2, 4, 7, 11 | Video from a high point | Junction delay and conflicts |
| Travel time (floating car) | Station → Kandoth and back | Ride with phone GPS, 3 runs per peak | Where the time is lost |
| Parking survey | Main Road, both sides, 3–7 | Count parked vehicles every 30 min; note illegal/double parking | Parking eats lane width |
| Bus stop dwell | Nodes 5, 6, 7 | Time each bus stop and its effect on the queue | Buses blocking lanes |
| Pedestrian count | Node 4 and bus stands | Video | Crossings that stall traffic |
| Road geometry | All links and nodes | Tape/phone measurement of carriageway width, footpath, encroachment | Effective capacity |

Templates: `data/templates/`.

### Phase 3 — Analysis
- Convert counts to **PCU** (Passenger Car Units: a two-wheeler counts as a fraction of a car, a bus as more than one) and compute the **V/C ratio** (volume ÷ capacity) for each link.
- Junction delay and queue length at peak.
- Split traffic into **through** (enters and leaves the corridor) vs **local** (starts or ends in town).
- Before/after comparison around the temporary bypass opening, if we can get counts on both sides of that date — a rare natural experiment.

**Worked example (illustrative numbers, not data):**
In one peak hour on Main Road we count 900 two-wheelers, 500 cars, 150 autos and 40 buses.
With PCU factors of 0.5, 1.0, 1.2 and 2.2 (to verify against IRC:106):
900×0.5 + 500×1.0 + 150×1.2 + 40×2.2 = 450 + 500 + 180 + 88 = **1,218 PCU/hour**.
If parked vehicles leave an effective width that can only carry ~1,000 PCU/hour, V/C = 1,218 ÷ 1,000 = **1.22**. Above 1.0 means queues grow all hour. Clearing parking that restores ~1,400 PCU/hour of capacity brings V/C down to 0.87, without building anything.

### Phase 4 — Options, cheapest first
For each option we write: evidence, feasibility, risk, a small test, and a success measure.
1. **Management (low cost):** parking enforcement and no-parking stretches, loading time windows, relocating auto stands, bus bays set back from the lane, pedestrian crossings at fixed points.
2. **Circulation:** one-way pair using Main Road and the town link road (node 11), turn bans at the Central Bazaar junction, station pickup/drop zone.
3. **Junction redesign:** signal timing or a compact roundabout at node 4 and node 7.
4. **Supply (higher cost):** park-and-walk lots at the town edges, new links. Flyovers last, and only if the data demand it.

**Concept sketches (draft, no reliance on the new NH66):**
- [Concept B: old NH66 corridor fix, Kandoth → Perumba → bridge](docs/concept-B-nh66-corridor.md). **Primary**, because it targets where the jam is observed.
- [Concept A: town one-way loop](docs/concept-A-flow-plan.md). Secondary, because it loads the B1–B2 stretch.

**Simulator:** [`sim/index.html`](sim/index.html) is an animated corridor simulation, Today vs Concept B, with each measure toggleable. Illustrative and uncalibrated. Engine in `sim/engine.js`; build with `sim/index.src.html` + engine.

**3D live view:** [`sim3d/`](sim3d/) has the same engine on the real road shape, with a fly-over, junction cameras and a first-person ride-along. It uses three.js and the OSM ground map; serve the folder over http to run it locally.

### Automation track (runs alongside Phases 2–4)
Automation used only where the data show it helps. First build: an automated vehicle counter from video (A1), which the field work needs anyway. Then parking guidance, signal timing, train-arrival pickup management and bus-stand control, each gated on a hypothesis. Details: [`docs/automation-track.md`](docs/automation-track.md).

### Phase 5 — Report and pitch
A short evidence report to Payyanur Municipality, the Police traffic unit, and the Taluk Development Committee, with one pilot proposal (e.g., a 2-week parking-enforcement trial on Main Road with before/after travel times).

---

## 4. Working hypotheses (to be tested, not assumed)

- **H1:** On-street parking on Main Road reduces usable width enough to be the biggest single cause of delay.
- **H2:** Buses entering/leaving the old and new bus stands block Main Road at peak.
- **H3:** The Central Bazaar junction (node 4) is the critical bottleneck of the town core.
- **H4:** The Perumba bridge and Perumba junction (nodes 7–8) are driven mostly by NH66 through-traffic and will ease when the new bypass opens fully.
- **H5:** Train arrivals create short, sharp peaks at nodes 1–3.

## 5. Repo layout

```
README.md            Plan and current findings (this file)
map/                 Base map and annotated corridor map
data/templates/      Field survey sheets (CSV)
data/raw/            Raw counts (to come)
docs/sources.md      Every source with link and date
docs/progress-log.md Dated log of what was done
```
