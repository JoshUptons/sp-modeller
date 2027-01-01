# SP Modeller

SP Modeller is a Codex skill that turns measurements, sketches, photos and design requirements into a staged modelling brief for Sculta. Use it for a new building, an as-built survey or a remodel.

Start with the decision you need to make. For example, *can I reach the workbench while both vehicles are parked?* SP Modeller helps you identify which measurements matter, calculate the available space and flag anything you still need to check.

[Report a bug or suggest a feature](https://github.com/JoshUptons/sp-modeller/issues/new) · [Browse issues](https://github.com/JoshUptons/sp-modeller/issues) · [Contribute a change](#contributing)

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

Bug reports, examples, documentation fixes and code changes are welcome. You can [open an issue](https://github.com/JoshUptons/sp-modeller/issues/new) without submitting code.

### Report a problem or request a feature

1. [Search existing issues](https://github.com/JoshUptons/sp-modeller/issues) first. Add evidence to an existing report when it describes the same problem.
2. For a bug, include the smallest prompt or input that reproduces it, the steps you took, what you expected and what happened. Give units, measuring faces and relevant software versions. For a calculation error, include the expected result.
3. For a feature, describe the design decision you are trying to make and give an example of the desired behaviour.

**Issues and pull requests are public.** Use fictional or anonymised examples. Remove client names, addresses, location metadata, credentials and private drawings. Only share material you have permission to publish.

### Submit a pull request

1. Fork the repository, clone your fork and create a branch from the latest `main`. For larger workflow or file format changes, discuss the proposal in an issue first.
2. Keep each pull request focused on one change. Edit the [skill instructions](sp-modeller/SKILL.md), [question guide](sp-modeller/references/questions.md), [handoff checks](sp-modeller/references/handoff.md), [form](sp-modeller/assets/intake.html) or [helper](sp-modeller/scripts/intake.py) as appropriate.
3. Preserve the distinction between confirmed facts and test assumptions. Keep the form usable offline. If you change saved fields, test an older JSON file and document any migration steps.
4. Test the affected workflow. Use the checks below and explain anything you could not verify.
5. Push your branch and [open a pull request](https://github.com/JoshUptons/sp-modeller/compare) against `JoshUptons/sp-modeller:main`. Summarise the problem, the change and your test results. Link any related issue and include a redacted screenshot for visual changes.

### What to test

| Change | Check |
| --- | --- |
| Interview or prompts | Try a brief with a missing measurement and a conflicting source. Verify that Codex flags uncertainty and asks one relevant question at a time. |
| Form or saved data | Open the form offline, enter sample answers, save and reload. Check that values, statuses and sources survive. |
| Clearance calculation | Run the example above. Change the span to 8,940 mm and then 8,939 mm. The first should pass at zero margin and the second should fail by 1 mm. |
| Editable geometry | Change one controlling dimension, then two together. Check fixed faces and functional gaps, then restore the original values. |

For form and helper changes, these commands exercise the draft, prefill and review workflow. Run them from the repository root with fresh output filenames. Keep generated files out of your commit.

```sh
python3 sp-modeller/scripts/intake.py blank > sample.json
python3 sp-modeller/scripts/intake.py form sample.json sample.html
python3 sp-modeller/scripts/intake.py review sample.json
```

## Licence

SP Modeller is available under the [MIT License](LICENSE).
