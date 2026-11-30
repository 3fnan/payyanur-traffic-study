# Automation track — keeping vehicles moving

**Goal:** use automation where it actually reduces delay on the station → Perumba → Kandoth corridor, and nowhere else.

## The rule we follow

**Inference:** Automation manages the road space a town already has. It cannot add road width. If Phase 3 shows a link with V/C (volume ÷ capacity) above 1.0 because parked cars take up a lane, a smart signal will only manage the queue more neatly. So each automation idea below is tied to a hypothesis (H1–H5 in the README). We build it only if the data show that the problem it targets is real.

Order: **measure → fix the cheap causes → automate what is left.**

---

## A1. Automated traffic counting from video (build first)

- **What:** A Python tool that takes phone videos from Phase 2 and counts vehicles by type (two-wheeler, car, auto, bus, truck) in 15-minute bins. It can use an open-source object detector with line-crossing counting.
- **Why first:** The study needs it anyway, it saves days of counting by hand, and it carries no risk to the public.
- **Evidence:** Unknown how accurate detectors are on Kerala mixed traffic (autos, crowded two-wheelers). We will measure that ourselves.
- **Feasibility:** High. It runs on a laptop and needs no permission from anyone.
- **Risk:** Miscounts in dense or night traffic. Some autos may be classified as cars.
- **Small test:** Count one 15-minute clip from node 4 by hand, then run the tool on the same clip.
- **Success measure:** The tool's total for each vehicle type is within 10% of the hand count.

## A2. Parking occupancy and guidance (if H1 holds)

- **What:** Count free spaces at off-street lots (bus stand areas, municipal ground, station) and show them on a simple board or web page at Perumba junction and the station approach. This stops drivers cruising along Main Road looking for a space.
- **Evidence:** Unknown. We don't yet know how much Payyanur traffic is drivers looking for parking. The Phase 2 parking survey plus a sample of driver interviews will tell us.
- **Feasibility:** Medium. Needs lots with spare capacity and agreement from the municipality.
- **Risk:** If there is no spare off-street capacity, the board just says "full".
- **Small test:** For one week, a staff member posts the occupancy of one lot every 30 minutes on a WhatsApp group or a board.
- **Success measure:** Illegal parking on the Main Road segment drops by at least 20% compared with the week before.

## A3. Signal timing at the Central Bazaar and Perumba junctions (if H3/H4 hold)

- **What:** Fixed-time plans by time of day first. Adaptive control (timings that react to live queues) only if fixed timings fail.
- **Evidence:** Inference: closely spaced junctions in mixed traffic often need coordinated timings, or the queue from one blocks the other. This has to be checked with Phase 2 turning counts.
- **Feasibility:** Low to medium. Needs Police and PWD (Public Works Department) approval and hardware.
- **Risk:** A badly timed signal can be worse than a police officer directing traffic.
- **Small test:** Police direct traffic at node 4 on a fixed phase plan we design for one peak hour. We run timed drives before and after.
- **Success measure:** Median travel time from node 3 to node 7 at peak falls by at least 15%.

## A4. Train-arrival pickup management (if H5 holds)

- **What:** Train timetables are public, so the surge at the station can be predicted. Keep a pickup/drop lane clear and stage autos for about 10 minutes around each major arrival.
- **Feasibility:** High, and it needs no hardware. A printed schedule for staff is enough to start.
- **Small test:** Manage the 3 busiest arrivals on one day.
- **Success measure:** The queue length at node 2 during those arrivals is halved.

## A5. Bus stand entry and exit control (if H2 holds)

- **What:** A small signal, or a marshal, that holds Main Road traffic briefly so buses can leave in groups instead of one by one cutting across.
- **Small test:** A marshal at the new bus stand for one peak.
- **Success measure:** Total time Main Road is blocked by buses per hour drops by 30%.

---

## Not doing (for now)

- **Our own navigation or live congestion app:** Google Maps already does this. Recommendation: use its typical-traffic layer as a free data source instead.
- **AI or camera enforcement against the public:** It raises privacy and legal questions and needs police ownership. We only revisit it if the authorities ask.
