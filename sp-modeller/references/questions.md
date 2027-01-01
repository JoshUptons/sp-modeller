# Adaptive interview guide

Use the designer's vocabulary. Ask one relevant question, read the answer and skip anything already resolved. The lines below are examples, not a questionnaire to recite. Pair each question with the practical reason for the recommendation.

## Purpose and evidence

| When needed | Ask | Recommend |
|---|---|---|
| First use | What decision should this model support first? | Start with the least detail sufficient for layout, visual review, reconstruction, renovation, detailing or estimating. Record additional outputs for later. |
| Source set | Which files or measurements describe the latest condition? | Ask for versions, dates and a known length on each independent source. A dimensioned plan and one height reference usually resolve more than extra perspective photos. |
| As-built | Which wall, corner or survey point can we locate in every source? | Establish a common datum and control points. Preserve measured irregularities. Flag inaccessible or concealed areas. |
| Remodel | What stays, goes or changes in this option? | Mark retain, demolish and proposed by stable ID. Preserve the original and link each proposal to it. Record changes to openings, levels and circulation before finishes. |
| Site | What is the floor elevation relative to grade and the site reference? | Use a supplied survey origin. Otherwise propose a named exterior corner at finished floor, X along the principal wall, Y toward the rear, Z up. Record north only if known. |

## Shape and space

1. **Footprint.** “Where does the stated width start and end?” Recommend explicit exterior faces if the planning limit is external. Use finished internal faces if access or fit is controlling. If both are fixed, check layer build-ups. For non-rectangular plans request a dimensioned perimeter, setbacks, diagonals or surveyed vertices. Do not force a rectangle.
2. **Levels.** “Which elevation should each floor and roof edge meet?” Distinguish storey height, clear ceiling and structural depth. For split levels and stairs ask for connected datums, circulation and opening limits. Record separate storeys, offsets, voids and sloping grade.
3. **Layout.** “What spaces and access routes must fit?” Record adjacency, minimum clearances, equipment envelopes, partitions, orientation and fixed service locations. Use actual equipment data for clearance checks. Keep unknown services out of the model.
4. **Roof.** “Which dimension should stay fixed when the span changes?” For pitched roofs ask direction, controlling pitch or ridge elevation, eave datum and horizontal versus sloped projection. For barrels distinguish rise from radius, axis, skin, end cuts and overhangs. For flat or multiple roofs request drainage direction, plane boundaries and junctions only where needed. Check redundant dimensions before proceeding.
5. **Site and base.** “Which limits and surfaces are confirmed?” Separate site outline, pad or floor edges, thickness, elevation, slope, trench dimensions and known outlet. A visible drain surface does not imply a drainage design.

## Fit and access

Use this branch when space or circulation drives the decision. Ask the most consequential missing question first and skip resolved items.

- “What needs to remain usable at the same time?” Identify the occupied state, destination and route. In a garage, distinguish walking to a bench with cars parked from loading an SUV or driving in.
- “What is the largest item in that state, including projections?” Prefer measured envelopes with mirrors, racks and accessories. Record offsets from finished faces and equipment working depth separately from its footprint.
- “Which gap must remain clear, and between which faces?” Record the minimum, preference or comparison target, its source and whether equality is acceptable. Ask about the range of wall allowances on each side if exterior dimensions are fixed.
- “Which movements must we verify?” Trace door swings, tracks, raised tailgates, turning paths and user headroom only where relevant. A parked envelope supports only a static check. Keep other states open until supported.
- If a gap is tight, show the [signed margin](handoff.md#fit-and-edit-checks) and ask which controlling input may move. For example, where depth limits rear access, compare a deeper footprint before widening bays. Where dimensions are uncertain, show the tightest supported combination.

## Architecture and detail

- For each distinct wall, floor and roof assembly collect a layer sequence with thickness, reference face, material, extent and return rule. Ask whether a finish is geometric or texture-only. Separate structural depth from lining and exterior sheathing. Check both ends of each return.
- For each door, window or penetration collect ID, level, host, quantity, opening type, measurement basis, width, height, sill/head, location from named corner or centre, reveal and swing or travel. Ask how the opening follows host edits. Record frame, clear and leaf sizes separately. For an overhead vehicle door consider track and headroom constraints only when relevant. Do not infer a header.
- For repeated members ask orientation, section, support limits, maximum or exact pitch, starting anchor, end spacing and interruptions. Ask what happens at openings. Separate bearing geometry and engineering from visual clear spans. A framing visualisation can leave unknown connections open.
- For visualisation ask camera purpose, materials, colour, texture scale and surroundings after geometry. Recommend colour by element during design and by phase in remodels. For construction reviews ask which cutaways or sections must expose hidden interfaces.
- For costs request market and date, specifications, quantities versus stock, waste, procurement units, price basis, freight, labour and taxes. Default to CAD and Canadian sourcing for this workspace. Prefer the specified BC, Alberta or Saskatchewan location. Treat unpriced scope as unknown. For drawings ask intended use, views, scale, sheet size and revision.
- For automation ask which independent inputs should remain editable, the alternatives to compare, fixed dimensions and desired output files. Suggest the smallest meaningful edit test before a full matrix.

## Next question examples

“Six metres wide” plus vehicle access → “Does 6 m mean the clear space between finished walls or the outside footprint? I recommend using the clear width if parking fit is the constraint.”

A plan gives an outside width and a survey gives a different inside width → establish reference faces and assembly depth before treating the values as a conflict.

A confirmed rectangular footprint with no roof information → scope the base or floor plan, ask about wall heights or roof shape as appropriate, and leave the roof out. Do not request hardware or costing before deciding the envelope.
