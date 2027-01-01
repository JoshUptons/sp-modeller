# SP Modeller

SP Modeller is a Codex skill that turns measurements, sketches, photos and design requirements into a staged modelling brief for Sculta. Use it for a new building, an as-built survey or a remodel.

Start with the decision you need to make. For example, *can I reach the workbench while both vehicles are parked?* SP Modeller helps you identify which measurements matter, calculate the available space and flag anything you still need to check.

[Report a bug or suggest a feature](https://github.com/JoshUptons/sp-modeller/issues/new) · [Browse issues](https://github.com/JoshUptons/sp-modeller/issues) · [Contribute a change](#contributing)

## Choose a starting point

| Project | Start here |
| --- | --- |
| Existing floor plan | [Preserve the original and compare changes](sp-modeller/references/interiors.md#existing-floor-plan) |
| Kitchen and custom cabinetry | [Work through a cabinet run and an open drawer](examples/kitchen-remodel/) |
| Space planning | [Compare 33 detached garage layouts](examples/detached-garage/) |
| Curved geometry | [Inspect a garden shed roof](examples/garden-shed/) |

The [installed skill](sp-modeller/) contains the workflow and tools. The examples, [tests](evals/), [research findings](research/experimental-findings/) and [lessons learned](research/lessons-learned.md) stay in the repository.

## Install in Codex

Ask Codex to install the skill from the nested `sp-modeller` folder.

```text
Use $skill-installer to install https://github.com/JoshUptons/sp-modeller/tree/main/sp-modeller
```

Alternatively, download the [repository ZIP](https://github.com/JoshUptons/sp-modeller/archive/refs/heads/main.zip), extract it and copy the folder containing [SKILL.md](sp-modeller/SKILL.md) into `~/.codex/skills/` or your custom `$CODEX_HOME/skills/`. The installed path should end in `skills/sp-modeller/SKILL.md`. Restart Codex to load the skill.

## Start a project

Open your project folder in Codex, attach any relevant sources and try a prompt like this.

```text
$sp-modeller I’m planning an 8 m × 9 m detached garage, measured outside.
I need to park a car and an SUV and keep a rear workshop accessible.
Ask one question at a time, recommend what to measure next and flag
assumptions. Prepare a brief before starting the model.
```

For a remodel, try a different starting point.

```text
$sp-modeller Compare my site measurements with the attached floor plan.
Keep the existing layout intact. Prepare a separate option for widening
the kitchen doorway and flag any conflicting dimensions.
```

Expect a register of inputs and sources, unresolved questions, a staged Sculta prompt and checks for the proposed geometry. Ask explicitly when you want to start modelling. You can complete intake without Sculta. Running a model requires access to Sculta.

### Plan a kitchen or cabinet installation

```text
$sp-modeller Use my existing floor plan and measured wall offsets.
Keep the window and sink location fixed. Compare two cabinet runs
and check the aisle with the dishwasher open. Ask for missing
product data before modelling clearances.
```

In the form choose **Remodel** and select **Interior floor plan**, **Kitchen layout** or **Custom cabinetry** as needed. Combine them for a fitted kitchen. See the [installation questions and run-fit helper](sp-modeller/references/interiors.md) for checking a straight run against irregular walls.

### Answer in one sitting

Open [intake.html](sp-modeller/assets/intake.html) from your downloaded copy in a browser. It works offline. Choose the project type and outputs, then enter the measurements and their sources. Mark assumptions **Proposed** and leave unknowns **Open**.

Choose **Save answers (.json)** before closing. Use **Open saved answers** to resume, or give the JSON or copied brief to Codex with your source files. Keep completed forms in your project folder.

### Check a clearance

The optional helper uses Python 3 and its standard library. Run this example from the repository root. All lengths are whole millimetres.

```sh
python3 sp-modeller/scripts/intake.py fit --span 9000 --occupied 170 500 5100 2500 170 --target 500
```

The example reserves 170 mm for each wall, 500 mm in front of the SUV, 5,100 mm for the vehicle and 2,500 mm for the workshop.

| Result | Meaning |
| --- | --- |
| 560 mm free | Gap between the closed SUV and the workshop |
| 8,940 mm minimum depth | Outside depth needed for the 500 mm target |
| +60 mm margin | Extra depth before the gap falls below target |

Increasing both walls to 200 mm consumes the entire margin. Door swings, tailgate travel and the walking route still need separate checks. These example dimensions are illustrative. A successful fit check does not establish structural adequacy, code compliance or construction readiness.

## Contributing

[Report an issue](https://github.com/JoshUptons/sp-modeller/issues/new), [submit a pull request](https://github.com/JoshUptons/sp-modeller/compare) or share an anonymised worked example. Read the [contribution rules](CONTRIBUTING.md) and [testing guide](evals/README.md). Keep client files and identifying details private.

## Licence

SP Modeller is available under the [MIT License](LICENSE).
