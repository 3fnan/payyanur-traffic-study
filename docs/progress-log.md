# Progress log

## 2026-11-30
- Defined the study corridor: railway station → Main Road → Central Bazaar → Perumba junction/bridge → Kandoth.
- Built base map from OpenStreetMap tiles (zoom 16) and an annotated version with 11 numbered nodes.
- Found: NH66 Payyanur bypass under construction with a new Perumba river bridge; temporary opening announced in Oct 2026.
- Caught a naming trap: OSM's "Payyanur Bypass Road" is an internal town road, not the new NH66 bypass.
- Wrote the 5-phase study plan and working hypotheses H1–H5.
- Next: Phase 1 desk research; confirm whether the temporary bypass opening has happened.
- Added automation track (A1–A5). Decided to build A1, the automated video vehicle counter, first.
- Pushed repo to GitHub: 3fnan/payyanur-traffic-study.
- Drew Concept A 2D circulation plan: through traffic to the new NH66, a Main Road / town bypass road one-way pair, bus bays, park-and-walk, station zone. Westbound detour is about +0.9 km, so it only pays off if there is more than about 3 minutes of westbound queue delay.
- Revised Concept A to be town-only: removed dependence on the new NH66 bypass. Through traffic stays on old NH66; the shared NH66 stretch between Perumba jn and the bypass-road jn is the new key risk.
- Field observation from Afnan: jam runs Kandoth to the NH rejoin after Perumba bridge; worst at the bypass-road junction and the bridge-to-town entry. Drew Concept B (turn management, bus stop relocation, no-stopping corridor, keep-clear at bridge). B is now primary, A secondary.
- Built animated simulator (sim/). Illustrative result at 900 veh/h: full Concept B cuts Kandoth->bridge time ~13.7 -> ~4.9 min. At 1,100+ veh/h the B1 signal pushes the queue back onto the bridge, so 'B without signal' (police-managed) may be safer. To validate with field counts.
- Prepared a Google Earth KML (18 measurement pins + old NH66 line), a measurement sheet and a guide. Browser access wasn't available from this chat, so the measurements are to be done by Afnan in Google Earth Pro.
- Built 3D real-time view (sim3d/): OSM ground map, real NH66 alignment, fly-over, B1/B2/bridge cameras, first-person ride-along. Buildings and road widths are placeholders until the Google Earth measurements come in.
- 3D view: vehicles now drive along the town roads (into town at B1/B2 and out towards the junctions). Junction cameras re-aimed along the town roads. Added sliders for highway flow, share turning into town (default 30%) and traffic leaving town (default 300/h). Engine: town-origin vehicles now travel ~300 m (about 37 s) before reaching the junction queue.
