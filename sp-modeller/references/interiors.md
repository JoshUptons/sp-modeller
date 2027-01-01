# Existing plans, kitchens and fitted cabinetry

Select the smallest relevant scope. Reuse supplied answers. Ask one question at a time with a recommendation and its reason. Start with the first missing fact that could invalidate the layout.

## Existing floor plan

1. “Which area is changing and what must remain usable?” Recommend marking the boundary on a copy. Preserve the original plan, its date, scale, level and revision.
2. “Which measured length and corner can we identify on the plan?” Use a stable finished face and floor datum. Check a second direction and diagonals when possible. Record wall offsets, out-of-square corners, floor variation and ceiling lows. A scan or image may distort unevenly.
3. “Which openings, services and obstructions stay?” Tie jambs, casings, sill and head levels, columns, soffits, pipes, shutoffs, vents and outlets to the datum. Keep inaccessible services unknown. When evidence conflicts, compare the same phase and faces before resolving it.
4. Maintain an untouched existing model and separate option copies. Map each existing ID to retain or remove in each option. Give additions new IDs. Record moves at both old and proposed locations. Do not infer permission to remove a wall or relocate a service from a layout sketch.
5. Show an existing plan and a proposed plan at the same orientation and scale, with a change list and unresolved dimensions. Check adjacent room access and unchanged anchors.

## Kitchen layout

Ask which tasks or through routes must work simultaneously. Locate sink, prep, cooking, cold storage, island and seating only when relevant. Record handedness, users' access needs and clearance targets with their sources. Identify fixed services before comparing layouts.

For each appliance ask for the exact model and installation sheet revision. Keep appliance size, required cutout range, ventilation space, connection zone, panel thickness, hinge side, handle projection and service path distinct. If unknown, reserve only a confirmed opening. Flag unverified interfaces.

Measure the narrowest route from actual projections. Compare closed, open and simultaneous states. Include drawers opposite handles, dishwasher doors, appliance removal, occupied seats and corner returns. Track an extension beyond a closed face once. A single cross-section cannot prove the route works around an island. Give each state a separate result.

## Custom cabinetry and installation

Ask which run is most constrained. Use one row per piece in installation order.

| Run / ID | Host and origin | Type | W × H × D | Bottom level | Handing | Fixed or adjustable | Basis |
|---|---|---|---|---|---|---|---|

Separate base, tall and upper runs. Include appliance voids, corner reservations, end panels, scribes, fillers and reveals once. Distinguish carcass, finished front and worktop extents. At corners allocate the shared space once and verify swing and pull clearance on both returns.

Measure offsets from one control line at relevant heights and front/back depths. Use the common interval for a straight run. Ask which part may change before resolving a deficit. Never shrink a fixed appliance opening or assume surplus space can be absorbed.

For a free straight run, use the helper below from the skill directory with whole millimetres. Each sample is a left and right coordinate in the same axis. Ends are the minimum space required at each end, outside the listed widths.

```sh
python3 scripts/intake.py run-fit --sample 0 3600 --sample 8 3596 --sample 4 3592 --widths 18 600 900 600 750 600 18 --ends 50 50
```

This hypothetical run misses by 2 mm. The returned start range, when feasible, gives the possible left edges of the first listed piece. Intersect it with any fixed service alignments and maximum filler limits. Split at fixed anchors. Check height, depth and motion separately.

For installation review, ask about delivery route, assembly and tilt space, sequence, floor high point, levelling range, plinth, worktop, upper datum, crown and ceiling. Locate backing and fixings only from evidence. Request a dimensioned run elevation, section at the tightest interface, ordered schedule and site verification list as needed. Keep field measurements, product requirements and unresolved trades visible before fabrication.
