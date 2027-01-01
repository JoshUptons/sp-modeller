# Contributing to SP Modeller

Bug reports, examples, documentation fixes and code changes are welcome. You can [open an issue](https://github.com/JoshUptons/sp-modeller/issues/new) without submitting code.

## Report a problem or request a feature

1. [Search existing issues](https://github.com/JoshUptons/sp-modeller/issues) first. Add evidence to an existing report when it describes the same problem.
2. For a bug, include the smallest prompt or input that reproduces it, the steps you took, what you expected and what happened. Give units, measuring faces and relevant software versions. For a calculation error, include the expected result.
3. For a feature, describe the design decision you are trying to make and give an example of the desired behaviour.

**Issues and pull requests are public.** Use fictional or anonymised examples. Remove client names, addresses, location metadata, credentials and private drawings. Only share material you have permission to publish.

## Submit a pull request

1. Fork the repository, clone your fork and create a branch from the latest `main`. For larger workflow or file format changes, discuss the proposal in an issue first.
2. Keep each pull request focused on one change. Edit the [skill instructions](sp-modeller/SKILL.md), [question guide](sp-modeller/references/questions.md), [handoff checks](sp-modeller/references/handoff.md), [form](sp-modeller/assets/intake.html) or [helper](sp-modeller/scripts/intake.py) as appropriate.
3. Preserve the distinction between confirmed facts and test assumptions. Keep the form usable offline. If you change saved fields, test an older JSON file and document any migration steps.
4. Test the affected workflow. Use the checks below and explain anything you could not verify.
5. Push your branch and [open a pull request](https://github.com/JoshUptons/sp-modeller/compare) against `JoshUptons/sp-modeller:main`. Summarise the problem, the change and your test results. Link any related issue and include a redacted screenshot for visual changes.

## What to test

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

## Evidence for changes

Run [the relevant checks](evals/README.md) and report which ones ran. For a fit correction, include a small failing input, the expected signed margin and the actual result after the change. For interview changes provide a short anonymised exchange and explain which question should change. New examples should identify their sources, scope, assumptions, reproduction steps and limitations. Label synthetic studies explicitly. Keep private project files out of commits and screenshots.
