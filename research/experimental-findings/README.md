# Evidence by scope

| Question | Observation | Limit |
| --- | --- | --- |
| Can extra instructions improve a curved profile? | [Shed trials](../prompt-comparisons/) went from zero to six first-attempt matches in six trials per round. | Geometry and syntax changed together. |
| Does a valid model meet its purpose? | [Garage benchmark](../../evals/benchmarks/garage.csv) includes 16 short layouts with insufficient clearance among 33 valid geometries. | Closed vehicle envelopes only. |
| Can each width fit separately while a full run fails? | [Kitchen study](../../examples/kitchen-remodel/) has a minimum individual width of 3588 mm but only 3584 mm common to all samples. | Synthetic one-dimensional check. |
| Can a static pass fail during use? | A drawer reduces the example aisle from 950 to 450 mm. | One cross-section, no swept-volume test or site verification. |
