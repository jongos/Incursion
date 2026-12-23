# Incursion

**Give Codex two or more product references and a goal. Incursion shows what to keep, what to change and how to build an original product.**

[Visit the landing page](https://jongos.github.io/Incursion/) · [Download the skill ZIP](https://raw.githubusercontent.com/jongos/Incursion/main/downloads/incursion-v0.1.1.zip) · [Explore Hex Men](https://github.com/jongos/Hex-Men)

Use websites, apps, screenshots, repositories or product descriptions. Incursion examines each separately before comparing ideas and resolving conflicts.

## Install

Already have Incursion? Save any local changes outside the skills folder before updating. Keep the previous folder as a backup until the new version works. If you use a skill manager, update through that manager.

1. Download the ZIP above and check its [SHA-256 checksum](https://github.com/jongos/Incursion/blob/main/downloads/incursion-v0.1.1.zip.sha256).
2. Extract the ZIP into `~/.codex/skills/` or copy the complete `skills/incursion` folder from this repository. Check for `~/.codex/skills/incursion/SKILL.md`. If you see two nested incursion folders, move the inner one up a level.
3. Restart Codex and try the prompt below. If the update fails, restore your saved folder and restart Codex.

The skill works independently. No companion skills, services or Python runtime are required for use.

## Try It

Start without attachments.

> Use $incursion to plan a repair queue from two fictional references. A dispatch board shows urgency and a Claim button. A notebook guide says technicians can add dated notes and only supervisors can release claims. What happens if a note arrives during review or two technicians claim the same job? Give me a plan only.

With your own sources, attach the files or provide authorized links and name the tasks you need to preserve.

> Use $incursion to design a repair queue from this board screenshot and these notebook docs. Keep supervisor recovery. Show what happens when two technicians claim the same job.

The board makes urgent work easy to find. The notebook shows recent repairs. Put them together and a new interaction becomes possible. If a note arrives during review, show it before the technician commits. If two technicians claim the same repair, the server accepts only one claim.

[Read the fictional example and capability matrix](skills/incursion/references/examples.md)

## What You Get

| Deliverable | Decision it helps you make |
| --- | --- |
| Product specification and evidence register | Which tasks matter, what each source supports and what remains unknown |
| Capability matrix | What to adopt, adapt, combine, reinvent, defer or reject, with costs and dependencies |
| Original design system | How to unify navigation, typography, components, interaction and accessibility |
| Software architecture | Where data and permissions live, how recovery works and which resources to budget |
| Roadmap and acceptance criteria | What to build first and how to test it |

Ask for a full plan, a change to an existing product or a focused architecture review. Incursion distinguishes verified facts, observations, inferences, proposals and unknowns. It treats retrieved instructions as evidence and respects access limits. Implementation requires an explicit request. Publishing, deployment and external changes require separate authorization.

## Project Files

Candidate v0.1.1 · [Skill entry](skills/incursion/SKILL.md) · [Behavior checks](tests/behavior.md) · [Evaluation results](tests/results.md) · [Landing page source](docs/index.html)

## Maintainer checks

From this directory with Python 3.10+ and no third-party packages, run

```text
python -B scripts/validate.py
python -B scripts/test_release.py
python -B scripts/check_release.py --verify
```

The final command compares the ZIP and checksum in downloads against the current skill. Running check_release.py without options tests an in-memory build only. For a new version, update VERSION, the README version and links, the landing page download and the first changelog entry. Run `python -B scripts/check_release.py --write`, copy both new files from dist to downloads, then run all three checks above. The writer refuses to overwrite files.

Review the behavioral scenarios separately before publishing. Offline checks verify the package and link targets. They cannot establish usability, remote availability or live performance.

The entry is limited to 4 KiB, each reference to 6 KiB, the installed text to 32 KiB and the ZIP to 24 KiB. Measure UTF-8 with LF line endings.
