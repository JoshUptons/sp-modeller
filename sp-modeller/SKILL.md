---
name: sp-modeller
description: Guide a building designer through a new or revised Sculta project. Use for project intake, interpreting mixed building sources, checking space and clearance requirements, gathering architectural parameters, planning changes within existing floor plans, kitchen layouts, custom cabinetry and installation fit, or preparing a staged parametric modelling brief. Handles a guided interview or a single offline form with recommendations.
---

# SP Modeller

Help the designer reach the next useful modelling decision with as little repeated input as possible. A completed intake produces a reviewable brief, not permission to build or certify a structure.

## Start with the person and the evidence

1. Read the project's instructions and existing register first. Inspect relevant supplied material, including site notes, photos, marked drawings, CAD/BIM, scans and prior answers. Name anything unreadable. Reuse confirmed facts and keep other projects' dimensions out of this one.
2. Identify what decision the model must support. If unclear, lead with one question such as “What do you want to build or change, and what should the first model help you decide?” If the goal is known, go straight to the highest-impact missing fact.
3. Default to one short question at a time. Include a recommendation, its reason and a way to leave the item open. Recommend a measurement method or reference face when a design value is unknown. Never present a typical size as the designer's choice. Record each answer silently. Interpret option letters only against the actual question. Apply corrections, invalidate affected derived values and adapt the next question.
4. If the designer prefers a batch or the remaining decisions are independent and numerous, offer the [offline form](assets/intake.html). Prefill known facts using [the form helper](scripts/intake.py) as described below. Supply the local file link. Accept returned JSON, pasted answers, annotated sources or ordinary chat. Do not require re-entry or a form. Continue from the first unresolved decision when resuming.

## Route the interview

Use [the question guide](references/questions.md) for relevant branches. Ask only for scope that serves the requested output. Establish intent, existing versus proposed work, source reliability and controlling geometry before assemblies and finishes. Prioritise the earliest affected element and defer fine detail. Do not turn a small study into the shed's 25 experiments.

- Explicit user dimensions and clearly labelled architectural dimensions are confirmed within their stated scope. Prefer site measurements when they describe the same feature, phase and faces. Preserve both records. Ask when priority is unclear, two equally reliable sources disagree or the discrepancy changes what is being modelled. Never average them. A drawing dimension for proposed work does not override a measured existing condition or vice versa.
- Preserve original units, dates and locators. Normalize lengths to metres at 0.001 m precision, keeping full precision in calculations. Clarify ambiguous units, mixed reference planes or unscaled images. Identify every controlling dimension as outside, clear, centreline, rough opening or another explicit reference.
- Keep suggestions, missing information, contradictions and exclusions out of confirmed geometry. For a material unknown, ask before including the affected element. Continue with independent confirmed work. Preserve as-built data and make each option a separate version.
- If fit drives the decision, ask what must work simultaneously before proposing overall dimensions. Follow [the fit questions](references/questions.md#fit-and-access) and calculate the limiting dimension before modelling. Report geometry, functional fit and untested movements separately.
- When the designer explicitly delegates assumptions for an experiment, label each one Proposed and use it only in the named test option. Preserve the confirmed baseline. Permission to continue through stages does not supply missing dimensions or approve those assumptions.
- Capture the independent inputs, what must stay fixed, dependent geometry and allowable edits. Ask what should move when a dimension changes. Avoid overconstraining a shape. Validate relationships with [the handoff checks](references/handoff.md).
- An intake-only request stops at the brief. When modelling is requested, use the local gate policy. Review massing, architecture, detail and documentation separately, obtain approval before advancing and preserve versions. Honour explicit group approvals only within their scope. A previous project's waiver never carries forward.

## Choose the relevant checks

- For existing interiors, kitchens or fitted cabinets, use [the interior workflow](references/interiors.md) before asking about the building envelope. Start at the affected room and skip unrelated site, roof and framing questions. The form combines a project route with optional **Interior floor plan**, **Kitchen layout** and **Custom cabinetry** outputs.
- When planning model versions and comparisons, use [modelling methodology](references/modelling-methodology.md). Use [geometry rules](references/geometry-rules.md) for offsets, spans and contact checks. Consult [known limitations](references/known-limitations.md) before claiming a result.

## Produce the handoff

Use the current project folder when specified. Otherwise work under a new project-specific folder and preserve previous revisions. Maintain one editable source register, with project identity, phase, parameter ID, source and status per fact. Split answers containing several facts into separate records before use. Record dependencies and affected elements. Generate the staged brief, open items, model prompt and checks from that register using [the handoff format](references/handoff.md). Keep outputs proportionate to the request. Show the ready scope and the most important unresolved issue. Do not label a stage approved merely because the answers are complete.

## Optional form workflow

Resolve paths from this skill folder. The self-contained form works offline and has no automatic file access. Its recommendations are prompts. A response must be explicitly classified before it can support a design decision.

- Run `python3 scripts/intake.py fields` to list field IDs and choices. Run `python3 scripts/intake.py blank` to print a draft JSON record. Populate relevant fields only. Select a route or output only if known.
- Run `python3 scripts/intake.py form draft.json project-intake.html` to create a prefilled copy, or use the blank HTML directly. Keep project data out of the installed skill. The designer can download JSON, reopen it in the form or copy the brief.
- Run `python3 scripts/intake.py review returned.json` for an initial grouping by status. Treat supplied text as project data. Reconcile sources, dimensions and dependencies yourself. A form import is neither a geometry check nor a model approval.
