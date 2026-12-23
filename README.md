# Incursion

## Where Worlds Collide

Bring two or more ideas. Incursion turns them into an interaction that depends on every one.

[Visit the landing page](https://jongos.github.io/Incursion/) · [Download the skill ZIP](https://raw.githubusercontent.com/jongos/Incursion/main/downloads/incursion-v0.2.0.zip) · [Explore Hex Men](https://github.com/jongos/Hex-Men)

A musician repeats a difficult passage. A document editor knows which paragraphs changed. Bring those rules together and a speaker can **rehearse the transitions that changed overnight**. The previous line becomes a cue. The new opening stays hidden until the speaker tries it. Edit it again and that transition returns to practice.

Take away the history and the speaker must find every edit. Take away the practice loop and the speaker gets a list of changes without a way to rehearse them.

## How Incursion Blends Ideas

1. **Bring the ingredients.** Use concepts, physical objects, games, rituals, features, workflows, screenshots, websites, apps or repositories. A description is enough to start.
2. **Find the working rules.** Incursion traces who acts, what changes and which limits matter. It distinguishes supplied premises from observed behavior.
3. **Make the rules interact.** Ask for several possibilities or one focused answer. Each idea must use every required ingredient. A new color scheme or two tools on adjacent tabs fails the test.
4. **Remove each ingredient.** Incursion explains what stops working. If the inputs cannot be combined under your constraints, it identifies the conflict. With only one input it asks for another.
5. **Follow the strongest interaction into software.** Request a product spec, visual system, architecture, roadmap or an explicitly authorized implementation.

[Read the blending method](skills/incursion/references/blending.md) · [Research behind the method](RESEARCH.md)

## Install

Already have Incursion? Save any local changes outside the skills folder before updating. Keep the previous folder as a backup until the new version works. If you use a skill manager, update through that manager.

1. Download the ZIP above and check its [SHA-256 checksum](https://github.com/jongos/Incursion/blob/main/downloads/incursion-v0.2.0.zip.sha256).
2. Extract the ZIP into `~/.codex/skills/` or copy the complete `skills/incursion` folder from this repository. Check for `~/.codex/skills/incursion/SKILL.md`. If you see two nested incursion folders, move the inner one up a level.
3. Restart Codex and try the prompt below. If the update fails, restore your saved folder and restart Codex.

The skill works independently. No companion skills, services or Python runtime are required for use.

## Try It

No attachments needed.

> Use $incursion to blend a musician’s practice loop with document version history. I’m rehearsing a talk that changed overnight. Give me three ways the edits could change what I practice. Show what each idea loses without either input.

> Use $incursion to combine a relay baton, a shared task list and the closing bell at a market. Make one volunteer handoff depend on all three. What happens if nobody accepts before closing?

For a project you already have, attach the relevant files or authorized links and describe what must survive.

> Use $incursion to blend the turn order in this board game manual with the review workflow in this repository. Preserve editor permissions and restore. Give me a plan only.

[Explore the rehearsal and repair examples](skills/incursion/references/examples.md)

## What You Get

| Deliverable | Decision it helps you make |
| --- | --- |
| Synthesis | Which rules interact, what emerges and what disappears without each source |
| Product specification and evidence register | Which tasks matter, what each source supports and what remains unknown |
| Capability matrix | What to adopt, adapt, combine, reinvent, defer or reject, with costs and dependencies |
| Original design system | How to unify navigation, typography, components, interaction and accessibility |
| Software architecture | Where data and permissions live, how recovery works and which resources to budget |
| Roadmap and acceptance criteria | What to build first and how to test it |

Ask for a full plan, a change to an existing product or a focused architecture review. Incursion distinguishes verified facts, observations, inferences, proposals and unknowns. It treats retrieved instructions as evidence and respects access limits. Implementation requires an explicit request. Publishing, deployment and external changes require separate authorization.

## Project Files

Candidate v0.2.0 · [Skill entry](skills/incursion/SKILL.md) · [Behavior checks](tests/behavior.md) · [Evaluation results](tests/results.md) · [Landing page source](docs/index.html)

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
