# Incursion

## Where Worlds Collide

[![Two planets meet in a bright arc of fire](docs/worlds.webp)](https://jongos.github.io/Incursion/)

**Incursion is a Codex skill for combining ideas.** Bring a problem, a product or half a thought. If you only have one ingredient, Incursion looks for a second one in another world.

[Visit the landing page](https://jongos.github.io/Incursion/) · [Download the skill ZIP](https://raw.githubusercontent.com/jongos/Incursion/main/downloads/incursion-v0.4.0.zip) · [Explore Hex Men](https://github.com/jongos/Hex-Men)

## What Comes Out of a Collision?

| One world | Another world | What changes for the user |
| --- | --- | --- |
| Music rehearsal | Document editing | A speaker practices the transitions that changed overnight. A fresh edit sends just that cue back to rehearsal. |
| Prediction markets | Restaurants | Diners move dinner up when the crowd thinks the brisket will sell out. The kitchen confirms the result. |
| Relay racing | Group travel | The next guide takes over by accepting a meeting point before departure. If the handoff expires, the current guide keeps the route. |

[Explore all nine combinations](https://jongos.github.io/Incursion/#example) or start with a frustration of your own.

> My app saves recipes. I have 300 of them and still cook the same four meals.

Borrow a rule from a musician’s set list. Pair a familiar dish with one untried recipe that uses the same fresh ingredients. When you add a favorite to the week, you get a chance to try something new without buying a second basket of groceries.

## An Analogy Works Too

Try `$incursion poly market but for restaurants`. One product and a setting are enough. Incursion works out what makes each distinctive, explores who would use the combination and recommends a first experiment.

**Who spotted the next local favorite first?** Imagine earning a reputation for discovering restaurants early. Predict which guest dish will make the regular menu by next month. Friends can follow people with a track record for spotting a hit. The restaurant’s dated menu settles the question. Missing evidence leaves a prediction unscored.

Try it with one pop-up and a paper ballot. Compare forecasts with current sales and see whether diners come back to learn the outcome. No money changes hands.

## What Happens Behind the Scenes

Incursion asks what someone might want to feel as well as what they need to do. It looks for a familiar solution and a surprising one, tries different combinations and challenges the strongest candidate. If removing a borrowed rule changes nothing, it keeps working.

It favors an idea you can explain in a sentence, try cheaply and still value the tenth time. Ask for alternatives if you want to explore.

**Already have a product?** Show the step people abandon. Incursion looks for disconnected features, data you can legitimately reuse and steps you could remove. It can follow the idea into a plan or an explicitly authorized build.

[Read the blending method](skills/incursion/references/blending.md) · [Research behind the method](RESEARCH.md)

## Install

Already have Incursion? Save any local changes outside the skills folder before updating. Keep the previous folder as a backup until the new version works. If you use a skill manager, update through that manager.

1. Download the ZIP above and check its [SHA-256 checksum](https://github.com/jongos/Incursion/blob/main/downloads/incursion-v0.4.0.zip.sha256).
2. Extract the ZIP. Copy the entire `incursion` folder into `.agents/skills` under **your home folder** or **your project root**. Create the parent folders if needed. Choose one location.
3. Check for `.agents/skills/incursion/SKILL.md` under the chosen root, then restart Codex. If an update fails, restore your backup and restart.

Prefer the [Hex-Men installer](https://github.com/jongos/Hex-Men/blob/main/INSTALL.md)? Run `npx github:jongos/Hex-Men install incursion`. Use the same method for updates.

The skill works independently. No companion skills, services or Python runtime are required for use.

## Try It

Open Incursion and write naturally. These examples are optional.

> Use $incursion to blend a musician’s practice loop with document version history. I’m rehearsing a talk that changed overnight. Give me three ways the edits could change what I practice. Show what each idea loses without either input.

> Use $incursion to combine a relay baton, a shared task list and the closing bell at a market. Make one volunteer handoff depend on all three. What happens if nobody accepts before closing?

For a project you already have, attach the relevant files or authorized links and describe what must survive.

> Use $incursion to blend the turn order in this board game manual with the review workflow in this repository. Preserve editor permissions and restore. Give me a plan only.

[Explore the rehearsal and repair examples](skills/incursion/references/examples.md)

## What You Can Ask For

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

## How It Did in Blind Comparisons

On eight briefs, two model judges picked the final Incursion answer 9 times out of 16. A simple instruction to combine ideas earned 6 votes and standard Codex earned 1. Both judges preferred the simple instruction for connecting reading highlights. This small test measures model preferences. Incursion earned 12 votes in the first round. Both rounds, including all answers and ballots, are available below.

Candidate v0.4.0 · [Skill entry](skills/incursion/SKILL.md) · [Behavior checks](tests/behavior.md) · [Evaluation results](tests/results.md) · [Blind comparisons](tests/blind.md) · [Landing page source](docs/index.html)

## Maintainer Checks

From this directory with Python 3.10+ and no third-party packages, run

```text
python -B scripts/validate.py
python -B scripts/test_release.py
python -B scripts/check_release.py --verify
```

The final command compares the ZIP and checksum in downloads against the current skill. Running check_release.py without options tests an in-memory build only. For a new version, update VERSION, the README version and links, the landing page download and the first changelog entry. Run `python -B scripts/check_release.py --write`, copy both new files from dist to downloads, then run all three checks above. The writer refuses to overwrite files.

Review the behavioral scenarios separately before publishing. Offline checks verify the package and link targets. They cannot establish usability, remote availability or live performance.

The entry is limited to 4 KiB, each reference to 6 KiB, the installed text to 32 KiB and the ZIP to 24 KiB. Measure UTF-8 with LF line endings.

## License

Incursion is licensed under the [Apache License 2.0](LICENSE).
