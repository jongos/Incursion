# Incursion

**Turn the strongest ideas from several products into one original product plan.**

[Visit the landing page](https://jongos.github.io/Incursion/) · [Download the skill ZIP](downloads/incursion-v0.1.0.zip) · [Explore Hex Men](https://github.com/jongos/Hex-Men)

Give Codex a goal and two or more websites, apps, screenshots, repositories or product descriptions. Incursion studies each separately, then explains which ideas work together, which conflict and what you could build that neither reference offers on its own.

## Install

1. Download the ZIP above and check its [SHA-256 checksum](downloads/incursion-v0.1.0.zip.sha256). If you already have an incursion folder, preserve any local changes before updating.
2. Extract the archive into `~/.codex/skills/` or copy the complete `skills/incursion` directory from this repository. Check that you have `~/.codex/skills/incursion/SKILL.md`.
3. Restart Codex, attach your references and invoke `$incursion`.

The skill works independently. No companion skills, services or Python runtime are required for use.

## Try It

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

Candidate v0.1.0 · [Skill entry](skills/incursion/SKILL.md) · [Behavior checks](tests/behavior.md) · [Landing page source](docs/index.html)

## Maintainer checks

From this directory with Python 3.10+ and no third-party packages, run

```text
python -B scripts/validate.py
python -B scripts/test_release.py
python -B scripts/check_release.py
```

The release check builds in memory. Add --write to create the ZIP and SHA-256 sidecar in dist without replacing files. Use --verify to check the published files in downloads against the current source. Distribute only the skill directory. The scripts and evaluation prompts stay here. Checks cover this repository's simple Markdown links and fixed metadata format. They do not establish behavioral quality or live performance.

The entry is limited to 4 KiB, each reference to 6 KiB, the installed text to 32 KiB and the ZIP to 24 KiB. Measure UTF-8 with LF line endings. Copy both generated files from dist to downloads for a new version. Update VERSION, the README candidate and filename, and the first changelog entry together. Review behavioral outcomes before release.
