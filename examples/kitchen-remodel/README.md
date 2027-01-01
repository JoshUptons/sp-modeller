# A kitchen within an existing plan

**Synthetic example.** The numbers below illustrate a design decision. They are neither a survey nor cabinet specifications.

> Keep the existing entry and fit a straight run and an island. Can I still get past the drawers while someone is using them?

[Existing plan](existing.sculta) · [Option B](option-b.sculta) · [Sample answers](intake.json)

![Plan with blue cabinets, an orange island and the retained entry marked in green](plan.png)

The plan is 3600 × 3300 mm. The origin is the lower left finished corner. X runs right along the cabinet wall and Y runs up the plan. Retain the entry on the left from Y 1250 to 2150. The grey floor and 1 mm coloured footprints are diagram markers. They show no wall construction or mounting heights.

## Check the cabinet run

The left and right offsets below share a datum. All dimensions are in mm.

| Sample | Left | Right | Individual span |
| --- | ---: | ---: | ---: |
| Low | 0 | 3600 | 3600 |
| Middle | 8 | 3596 | 3588 |
| High | 4 | 3592 | 3588 |

The shared interval runs from 8 to 3592. That leaves 3584, even though the smallest individual span is 3588. Reserve at least 50 at each end. Option A needs 18 + 600 + 900 + 600 + 750 + 600 + 18, plus the two end spaces. It misses by 2.

In B only the adjustable 750 unit changes to 700. The first panel can start between X 58 and 106. Centring it at X 82 leaves 74 each side. All other widths stay fixed. The end spaces are reserved, with filler limits and scribing still to verify.

## Check circulation independently

| State | Calculation | Gap | Margin against the example 900 target |
| --- | --- | ---: | ---: |
| A, closed | 3300 − 650 run − 900 island − 900 rear route | 850 | −50 |
| B, closed | 3300 − 650 run − 800 island − 900 rear route | 950 | +50 |
| B, drawer open | 950 − 500 extension | 450 | −450 |

**Neither option meets the requested open-drawer route at this section.** The drawer overlaps the island in X. Confirm whether the route must stay here or may pass around an end. Check the full path, corner swings, appliance sheets, services, installation access and the survey before committing to a design.

Run the [checks](../../evals/README.md) from the repository root. To reproduce the plan preview, run the following from this folder with Sculta 0.4.7.

```sh
sculta eval --strict --no-fs --scene --view top --size 700 --render plan.png option-b.sculta
```
