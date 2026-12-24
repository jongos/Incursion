# Blind comparison

[Four-way preview evaluation](next/README.md) · The historical three-way protocol and results follow.

Eight different briefs per condition, one response per brief. Each condition uses a fresh Codex context, the same ordered batch, no web or outside material, no attribution and a target of at most 95 words per answer. Honor any tighter user format.

- Standard Codex receives only the prompts and common instructions.
- Simple instruction adds “Combine ideas creatively to produce a useful original solution.”
- Incursion uses the skill and its references. Round one read the candidate source. Round two read the extracted final ZIP.

Shuffle the three answers independently per prompt. Give two fresh judges only prompts and lettered responses, in different orders. Hide source identities until both ballots are complete. Score originality, usefulness, coherence, surprise and feasibility on a 1–5 scale. A 1 indicates a serious flaw, 3 adequate and 5 exceptional. Choose one preferred answer for the user independently of numeric totals. Preserve both votes when judges disagree. Report wins and weaknesses across all prompts. No paid services or human panel required.

## Results

Two model judges chose Incursion in 12 of 16 decisions on the first candidate. We repeated the comparison after refining handoff and recovery instructions. Two fresh judges chose the final build in **9 of 16 decisions**. The second round kept the two baseline answer sets fixed, regenerated all eight Incursion responses and reshuffled the order. The first round used the same blending method. Both rounds used the [same prompts](briefs.txt).

| Brief | First judge pair | Final judge pair |
| --- | --- | --- |
| Finding design references | Incursion / Incursion | Simple / Simple |
| Returning borrowed tools | Incursion / Incursion | Incursion / Incursion |
| Jazz laundromat | Incursion / Incursion | Incursion / Incursion |
| Expense reports | Incursion / Incursion | Incursion / Incursion |
| Bandmate matching | Incursion / Incursion | Incursion / Incursion |
| Elevator introductions | Incursion / Simple | Incursion / Simple |
| Private film ballot | Standard / Incursion | Standard / Simple |
| Reading highlights | Simple / Simple | Simple / Simple |

Final round scores are averages of 16 ratings per condition. The numeric ratings and the preference vote are separate.

```text
arm votes originality usefulness coherence surprise feasibility
standard 1 3.44 4.19 4.88 3.44 4.50
simple 6 3.75 4.69 4.88 3.50 4.12
incursion 9 4.31 4.50 4.56 4.19 4.50
```

The strongest repeat wins changed who acts or when. One example lets people who can line-dry take a washer when dryers are backed up. A reciprocal audition makes each potential bandmate both lead and respond.

Both judge pairs preferred the simple instruction for reading. Linking passages across chapters using unusual shared words surprised them more than comparing the first and last highlight. The final film answer also left the draw ambiguous. Drawing one slip per pair could draw every pair. A single public draw from a hat containing one slip for each eligible pair is clearer. For design references the judges favored retrieving matches from the brief immediately.

## Limits and audit

This is a small model-judged exercise, with the same model family generating and grading. There was no human panel. Each generator received eight prompts together and each judge saw a whole packet. Wording and length could give clues even with identities hidden. Incursion tended to use more of the word allowance. The rounds reuse prompts and baselines and are not independent samples. Differences cannot be attributed to a single edit. These results do not establish general superiority.

The answers and votes were transcribed from independent contexts. The script checks shuffled packets against the source responses and keys. Judge choices were recorded before decoding. Inspect the [initial packet](comparison/packet0.json) or [final packet](retest/packet0.json) before opening their keys. Each folder includes both packets, the conditions, key and ballots.

```text
python -B scripts/compare.py score tests/comparison
python -B scripts/compare.py score tests/retest
```

For a new run use an empty directory with standard.json, simple.json and incursion.json. Each holds a JSON array of eight answers in prompt order. Run `python -B scripts/compare.py prepare DIRECTORY`. Give one packet to each fresh judge. Keep the key and other files out of view. Save votes0.json and votes1.json following the [ballot format](retest/votes0.json) with scores in the order above. Run score only after both ballots are fixed.
