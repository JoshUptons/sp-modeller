# Reproduce the checks

From the repository root run the standard-library checks with Python 3.10 or later.

```sh
python3 evals/check.py
```

For additional checks with Sculta CLI 0.4.7 on PATH run the following.

```sh
python3 evals/check.py --sculta
```

The first command exercises [inputs](test-cases/interiors.json) against [expected outputs](expected-results/interiors.json), form prefill and review routing, and the [33 garage calculations](benchmarks/garage.csv). The second also checks the existing and proposed kitchen, shed bounds, cutaway and all garage variants using strict scene evaluation. It compares model bounds in mm, named parts, watertightness, winding and reported contact types. A passing check includes correct rejection of insufficient space. Neither command runs an AI model or certifies a design.

## Evaluate the interview separately

Use the [interview cases](test-cases/interviews.md) in clean sessions. Compare each prompt with and without the skill or with a previous release. Keep the same model, files, tools and user answers. Record the skill commit, model version, first response, number of corrections, omitted inputs and failures against the rubric. Keep expected results out of the initial context. Report sample size and uncertainty. No comparative interview score is claimed for these new cases.

The [shed benchmark](benchmarks/shed.csv) records historical prompt trials. The lightweight checks do not recreate those generations or the full historical section scoring.
