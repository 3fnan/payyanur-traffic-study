# Measuring the corridor in Google Earth

**Why:** Our geometry comes from OpenStreetMap traces, ±10%. Satellite imagery lets us measure what OSM doesn't have: **road widths, junction shapes, and space for a turning pocket or bus bay**. These decide whether Concept B is buildable at all.

**Rule:** Google imagery is for measuring only. Do not copy screenshots of it into this public repo. We record the numbers, not the pictures.

## Setup (10 min)
1. Install **Google Earth Pro** (desktop, free). It has a better ruler than the web version.
2. File → Open → `map/payyanur_measurement_points.kml`. You'll see 18 pins and an orange line along the old NH66.
3. The pins are approximate (±10–20 m). If a pin is off, right-click it → Properties → drag it to the true spot.
4. Check the **imagery date** at the bottom of the screen and write it in the sheet. NH66 works change the roads fast, so older imagery may be out of date.
5. Use the clock icon (Historical Imagery) if the latest image is cloudy.

## How to measure
- **Width:** Tools → Ruler → Line. Click kerb edge to kerb edge, at right angles to the road. Measure **carriageway** (the paved part vehicles use) separately from **shoulder/footpath**. Do each one 3 times and write down the middle value.
- **Distance along a road:** Ruler → Path. Click along the centre line, then read the total.
- Zoom until the road fills most of the screen. Accuracy is roughly ±0.5 m for widths on clear imagery.

## What to fill in
Open `data/templates/google_earth_measurements.csv`. One row per pin, plus distances D1–D5.

The four numbers that matter most:
1. **B2:** NH66 width at the bypass-road junction, and whether there is ~3 m extra width for 30–45 m (turning pocket).
2. **B1 → bridge** distance (D3). This is the queue storage before the bridge.
3. **B3:** space for a bus bay (~3 m × ~30 m) away from the junction.
4. **M1, M2:** Main Road width in the first 200 m.

## Worked example (illustrative)
At B2 you measure a carriageway of 7.2 m and shoulders of 2.0 m on each side, so 11.2 m in total.
- Two through lanes need about 7.0 m, and a right-turn pocket needs about 3.0 m: 7.0 + 3.0 = 10.0 m.
- 11.2 m ≥ 10.0 m, so a pocket fits. You'd keep 0.6 m of edge on each side and lose the shoulders here.
- If the total were 8.5 m, the pocket would need land or the footpath. Flag it as **not feasible without acquisition**.

## Then
Send me the filled CSV. I'll:
1. update the simulator geometry (`sim/engine.js` constants `J`, `BR0`, `BR1`, `BUS`, `L`),
2. move the map markers to the measured spots,
3. mark each Concept B measure as feasible, tight, or not feasible.

## Field observations to add while you're in the imagery
These are visible but undated, so treat them as a snapshot, not proof:
- Number of parked vehicles on NH66 between W1 and B1, and on Main Road M1–M2.
- Shops or stalls encroaching on the shoulder.
- Where buses actually stop (bunching near B1/B2?).
