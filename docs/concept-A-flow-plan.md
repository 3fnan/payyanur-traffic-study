# Concept A: 2D circulation plan, town-only (hypothesis, not validated)

![Concept A](../map/concept_A_flow_plan.png)

**Status:** Concept sketch to test against Phase 2 data. Nothing here is a recommendation yet.

## Scope decision (30 Nov 2026)
This concept **does not rely on the new NH66 bypass**. It uses only roads that exist today, so it has to work even if the bypass is delayed or never takes much traffic. Through traffic stays on the old NH66 (Kandoth → Perumba → bridge).

## The idea in one line
Turn the two parallel east–west roads into a **one-way pair**: Main Road carries traffic eastbound only, and the town "Payyanur Bypass Road" carries it westbound only. A one-way pair has no opposing traffic and fewer right-turn conflicts, and the space freed up can go to bus bays and footpaths.

## Elements

| Code | Element | Hypothesis it relies on |
|---|---|---|
| Grey | Old NH66 keeps all through traffic (Kandoth – Perumba – bridge) | none |
| Green | Main Road one-way eastbound (node 3 → Perumba) and no parking | H1, H3 |
| Blue | Town bypass road one-way westbound (NH66 → west), returning to Main Road at node 3 by the north–south link road | H1, H3 |
| J | Junction treatment at Central Bazaar, Perumba and the station approach | H3, H5 |
| B | Bus bays set back off Main Road at both stands | H2 |
| P | Park-and-walk lots (municipal ground and near Perumba: availability unknown) | H1 |
| S | Station pickup and drop zone | H5 |

## Rough geometry (measured off the map, ±10%)

Scale at zoom 16 and latitude 12.1°N is about 3.3 m per map pixel in the displayed image.
- Main Road from node 3 to Perumba junction: about **1.8 km**.
- Westbound loop (Perumba → town bypass road → link road → node 3): about **2.6 km**.

**Inference:** Westbound drivers would travel about **0.8–0.9 km extra (~50% longer)**. This only pays off if their time saved in queues is larger than that. Example: at 20 km/h, 0.9 km adds about 2.7 minutes. So Phase 2 travel-time runs need to show more than about 3 minutes of westbound delay on Main Road at peak.

## What could break it (risks)
- **Inference:** The loop shares about 0.5 km of the old NH66 between Perumba junction and the bypass-road junction with all through traffic. Both of those junctions become critical. If that stretch is already saturated, the loop adds load to the worst part of the network. Turning counts at nodes 7 and 11 decide this.
- **Unknown:** Width of the town bypass road and the north–south link road. If either is narrow or has heavy frontage activity, it cannot take Main Road's westbound flow.
- Shops on Main Road lose customers coming from one direction. Expect pushback from traders.
- Autos and two-wheelers may ignore a one-way rule unless it is enforced, especially for short trips.
- Emergency access to hospitals on Main Road and Annur Road needs checking.

## How we test it (cheapest first)
1. **Desk:** measure road widths on site at 6 points along each road of the loop.
2. **Data:** from turning counts, estimate the westbound volume that would move onto the loop.
3. **Trial:** a one-day or Sunday trial with police marshals and cones, with timed drives before and after.
4. **Success measure:** peak travel time from the station to Perumba, and back, falls by at least 20% in both directions combined.

## Alternatives still to sketch
- **Concept B:** keep two-way traffic and only ban parking, add bus bays, and treat the junctions (no one-way pair).
- **Concept C:** Main Road becomes pedestrian-priority (buses and autos only) at peak, with cars routed around.
