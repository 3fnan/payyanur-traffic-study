# Concept B: old NH66 corridor fix, Kandoth → Perumba → bridge (hypothesis, not validated)

![Concept B](../map/concept_B_nh66_corridor.png)

## Problem statement (field observation from Afnan, 30 Nov 2026)
- Queues start between **Kandoth and the point where the old NH66 rejoins the highway after the Perumba bridge**.
- The worst points are the **Perumba bypass-road junction** (B2) and the **entry into town from the Perumba bridge** into Main Road (B1 → B5).
- The congestion spills into the town.

Constraint: no reliance on the new NH66 bypass.

## Diagnosis (inference: to confirm with counts)
Measured off the map, ±10%:
- Kandoth → B2 (bypass-road junction): about **1.6 km**
- B2 → B1 (Perumba junction): about **0.5 km**
- B1 → Perumba bridge: about **190 m**

A two-lane highway with two busy junctions 500 m apart and a bridge 190 m from one of them is fragile. Three mechanisms probably drive the jam:
1. **Right turns block the through lane.** A vehicle waiting to turn right across oncoming traffic stops everything behind it. At B1 there are two right-turn flows: Kandoth → town, and town → bridge.
2. **Buses and stopped vehicles take away a lane.** The Perumba bus stop sits near B1/B2, and parked or stopped vehicles line the stretch.
3. **Queue spill-back.** A queue at B1 longer than about 190 m backs onto the bridge, where it cannot clear and blocks the other direction's turns.

## The package (cheapest first)

| Code | Measure | Mechanism it attacks |
|---|---|---|
| B4 | No stopping or parking from Kandoth to the bridge; merge minor side accesses | 2 |
| B3 | Move the Perumba bus stop away from the junction into a bay | 2 |
| B1 | At Perumba junction, ban the right turn from Kandoth into Main Road. Traffic from the bridge enters by a simple left turn. Town → bridge right turns get a signal phase or police phase | 1, 3 |
| B2 | Bypass-road junction becomes the main town entry from Kandoth, with a right-turn pocket so waiting vehicles don't block NH66 | 1 |
| B5 | First ~200 m of Main Road from Perumba: no parking, no auto stand, so turning-in traffic clears the highway at once | 3 |
| B6 | Keep-clear marking and enforcement so queues never sit on the bridge | 3 |

**Why split the town entry:** traffic from Kandoth turns right at B2, and traffic from the bridge turns left at B1. Each junction then has one less right-turn flow, and no single junction carries all of the town's inbound traffic.

## Small worked example (illustrative numbers, not data)
Suppose 300 vehicles/hour from Kandoth turn right into town at B1 at peak, and each waits on average 8 seconds in the through lane before a gap appears. That is 300 × 8 = 2,400 vehicle-seconds of lane blocking per hour, about **40 minutes of the hour** with the southbound lane partly blocked. Moving those turns to a pocket at B2 removes that blocking from the highway lane completely.

## Risks
- **Unknown:** Whether there is room for a right-turn pocket at B2. It needs about 3 m of extra width over a few tens of metres.
- More right turns at B2 load the town bypass road westbound. Check its width (same unknown as Concept A).
- Bus operators may resist moving the stop. Passengers walk further.
- Bans only work if they are enforced, especially for two-wheelers and autos.

## Data needed to decide (Phase 2 priority)
1. Turning-movement counts at **B1 and B2**, 15-minute bins, morning and evening peaks.
2. Queue length at B1 towards the bridge (does it reach the bridge, and how often?).
3. Bus stopping time at the Perumba stop.
4. Road width at B2 and along the first 200 m of Main Road.
5. Timed drives from Kandoth to the bridge and back.

## Small trial
On one weekday peak, with police help: enforce the right-turn ban at B1, put a marshal at B2, clear stopped vehicles from B4 and B5, and move the bus stop temporarily.

**Success measure:** median travel time from Kandoth to the bridge falls by at least 25%, and there is zero queue on the bridge.

## Concept A vs B
Concept A (one-way loop) puts *more* traffic on the B2–B1 stretch, which is exactly where the observed jam is. **Recommendation:** treat B as the primary concept and keep A as an option for the town core only after B is tested.
