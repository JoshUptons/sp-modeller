# From answers to a modelling brief

Keep the designer's raw intake alongside a versioned register. The register owns the active decisions. A returned form can contain mixed units, multiple features in one answer, suggestions or contradictory sources. Normalize one fact at a time.

## Register

Use an existing project schema if present. Otherwise create a Markdown table or CSV with the following columns, adding a row for every distinct instance or constraint.

| ID | Element / level / phase | Input as given | Normalized or rule | Basis / source / date | Status | Depends on | Affects |
|---|---|---|---|---|---|---|---|
| W01 | L1 envelope / proposed | 6 m | 6.000 m | Outside cladding, user brief | Confirmed | Independent | Wall limits, roof, pad |
| C01 | L1 room / proposed | Clear width | W01 minus left and right assemblies | Finished faces | Pending | W01, A01, A02 | Access check |

These examples are illustrative only. Use stable IDs. Retain the raw source precision and record survey or scan uncertainty independently of model precision. Never invent missing dates. Keep superseded values with their reason. Separate observations from interpretations. Track explicit exclusions and “not applicable” separately from missing answers. A proposed option is only a design input after confirmation. Derive a value only when the relationship, basis and all prerequisites are settled.

## Scope and checks

- Group by model stage. For each unresolved issue identify the affected objects, next question and impact. Independent objects can be ready while others are blocked. Unknown finish colour need not block confirmed massing. An unresolved outside versus inside dimension can block dependent walls and roof. “No windows” is a decision. A blank window field is unknown.
- Check units, dimension chains, closed outlines, orthogonality only when intended, level order, thickness sums, clear widths and opening bounds. Compare required clearances to available clearances. If outside width W controls, derive clear width as W minus both complete side build-ups. Do not subtract a texture-only finish.
- If a symmetric circular barrel is confirmed with chord W, rise h and equal wall-line elevations, derive R = W²/(8h) + h/2 and centre elevation = crown minus R. Check positive rise, valid arc branch, overhang reach, layer radii, common samples and radial versus vertical ends. If a radius is also stated, reconcile it. For a pitched plane derive rise from horizontal run and confirmed slope. Do not assume a centred ridge.
- For an overlay leaf, calculate signed coverage independently at both jambs and head. Section both wall and lining. A flush contact above an opening can coexist with side gaps. Check corner widths at multiple elevations, including just below the curved interface. Include exact endpoints of each lining top.
- Where a maximum pitch and balanced shorter end bays are confirmed, split runs at fixed anchors. Use ceil(span / maximum pitch) bays, retaining one bay when appropriate. Split residual length between ends after internal bays. Check duplicates, minimum member clearances and symmetry only where intended.
- Freeze confirmed geometry and test editable values on separate copies. Compare one change, interactions, restoration and unchanged parts. Use a full matrix only for small studies. Preserve failed first attempts and any repair count for experiments.

## Fit and edit checks

For each critical route or gap record the option, state, bounding faces, occupied lengths, target and source. Use one axis and common units. Calculate free gap = span − sum of occupied lengths, minimum span = occupied lengths + target, and signed margin = gap − target. For a garage depth measured outside, include front wall, inside front offset, vehicle length, reserved rear work zone and rear wall. Exclude walls if already measuring clear depth. Do not double-count a bench inside a reserved zone. Check each vehicle separately and use the largest required span.

For a straight chain run `python3 scripts/intake.py fit --span 9000 --occupied 170 500 5100 2500 170 --target 500` from the skill folder. This illustrative millimetre case gives a 560 gap, 8940 minimum span and +60 margin. Adding 30 to each wall consumes the entire margin. Values are examples only. The helper tests an inclusive minimum. For missing inputs report unknown, never substitute zero. Keep a negative gap visible as overlap. Compare before rounding and flag margins within measurement uncertainty.

After modelling, measure from exported faces independently of the calculation. Report separately whether geometry is valid, each functional target is met, and what remains untested. Show the limiting gap in a plan or cutaway. A route needs checks along its full path. A static gap alone cannot establish moving clearance.

For editable models, vary each controlling input alone on copies, then combine interacting changes. Predict what moves and what remains fixed, including centres, rear anchors, clear faces, returns and roof edges. Recheck the same fit targets, restore the original and compare. A fixed coordinate can pass at baseline and fail after an edit. Repeated exports of one script measure replay stability. Only independent generations support prompt comparisons.

## Handoff structure

1. Project, revision, intended decision, existing conditions, option, outputs and confidence limits.
2. Register link, units, origin, levels, axes, fixed faces and known source conflicts.
3. Included objects by stage and ID, constraints and dependencies, exclusions, unresolved log and next material question.
4. A copyable prompt for the current modelling scope. Use confirmed inputs and justified derivations for the design. In an explicitly authorised experiment, identify separate test assumptions and their scope in the prompt. Replace all brackets before use. If no geometry is supported yet, withhold the modelling prompt and continue intake.
5. Acceptance checks with expected dimensions, view list, test edits and next approval gate. Do not claim checks ran until measured.

### Prompt pattern

> Create [scope] for [project and option] in Sculta using [verified interface/version, if known]. Use metres, 0.001 m precision, [datum and axes]. Create [IDs and groups] as separate editable elements. Set [independent inputs] once. Derive [relationships, boundary coordinates, curves and returns] from those inputs. When [specific inputs] change, preserve [invariants]. Share profile samples and exact terminal points. Omit [unconfirmed objects and later stages]. Verify [dimensions, sections, clearances, contacts and expected changes]. Return [requested files and review views] and report discrepancies.

For Sculta-Pipe, consult the installed syntax before generation. In 0.4.7, traverse closed boundaries continuously, reverse return profiles and omit repeated closing vertices. Use numeric degrees and avoid list slicing. Watch the 512-entry concatenated list and 2048 macro-call limits observed on this version. Use strict evaluation and complete scene export with `--scene`. Check node names, bounds, watertightness, component counts, section geometry, penetration and warning locations. Inspect front, side, plan, isometric and a useful interior cutaway. For many repeated components, separate layout calculations from solid generation. Report what came from Sculta and what came from other tools.

A geometry pass does not certify support, code compliance, permitting, safety or fabrication. Keep engineering and unresolved trade decisions visible. For takeoffs distinguish installed quantities, stock minima, waste and quotes. Exclude display markers from material volumes. If assemblies are undecided, label area-based pricing as a scenario. Give coverage, rounding, supplier, region, currency, rate date and exclusions. Leave unpriced scope unknown. Track model revision through estimates and drawings.
