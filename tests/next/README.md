# Incursion v0.5.0 preview evaluation

**Hold promotion.** The candidate led the vote count in all three sets. It missed the [roadmap](../../ROADMAP.md) coherence floor in set A by one point across 16 ratings (72 versus 73). That small difference does not demonstrate a real deficit, but the decision rule was fixed in advance. Keep v0.4.0 as the default.

## Blind comparison

The [original prompts](legacy/briefs.txt) are regressions. An independent author supplied [set A](a/briefs.txt) and [set B](b/briefs.txt) without access to the changes. The editor saw the new prompts during transfer after drafting the synthesis guidance. Both sets were saved before applying it. Neither set informed subsequent answer tuning. Use new holdouts next time.

Four fresh generator contexts each answered A, B and legacy in order. Each had the same 95-word limit, tighter user formats and no web. Standard received only the task. Simple added “Combine ideas creatively to produce a useful original solution.” Shipping and Incursion used the extracted stable and preview skills respectively, including their blending references. Each response was transcribed before judging. The four-way comparison includes the shipping answer directly, so the vote shares differ in scope from the earlier three-way rounds.

Two independent model judges received only lettered packets in different orders and the common five-point rubric from the [original protocol](../blind.md). Each scored all 24 briefs and picked one favorite per brief independently of the scores. Ballots were recorded before decoding. A split vote gives one vote to each pick. These are model preferences. Length, shared model family, batch context and manual transcription limit inference. No human participants, deployment or demand measurement.

| Set | Arm | Votes | Originality | Usefulness | Coherence | Surprise | Feasibility |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | incursion | 6 | 4.12 | 4.31 | 4.50 | 3.94 | 4.06 |
| a | shipping | 4 | 4.06 | 4.50 | 4.81 | 4.00 | 4.25 |
| a | simple | 4 | 3.81 | 4.25 | 4.56 | 3.81 | 4.19 |
| a | standard | 2 | 3.50 | 4.31 | 4.75 | 3.38 | 4.31 |
| b | incursion | 8 | 4.19 | 4.75 | 4.69 | 4.06 | 4.31 |
| b | shipping | 1 | 3.88 | 3.88 | 4.44 | 3.62 | 3.88 |
| b | simple | 4 | 3.75 | 4.44 | 4.62 | 3.62 | 4.31 |
| b | standard | 3 | 3.38 | 4.50 | 4.75 | 3.31 | 4.50 |
| legacy | incursion | 6 | 3.88 | 4.88 | 4.94 | 3.69 | 4.50 |
| legacy | shipping | 4 | 3.75 | 4.88 | 4.94 | 3.69 | 4.56 |
| legacy | simple | 2 | 4.00 | 4.31 | 4.75 | 3.69 | 4.31 |
| legacy | standard | 4 | 3.88 | 4.38 | 4.50 | 3.75 | 3.88 |

The candidate earned 20 of 48 votes, simple 10, shipping 9 and standard 9. Both judges chose the candidate for the crossword, tower delivery, pottery, dance recorder, umbrella storage and reading prompts. Standard won both votes on puppets and garden shifts. Simple won both on ferry tickets, banquet seconds and bandmates. The candidate’s tea offer gives a shy visitor two tins before introducing the samples, leaving the gesture unclear. The garden answer leaves part of the ten minutes unspecified. Favor an action someone can perform without filling in a gap.

## Reproduce

Run `python -B scripts/compare.py score tests/next/a` from the repository root. Repeat for `b` and `legacy`. The output includes both preferences per prompt. Each directory preserves the briefs, source arrays, shuffled packets, decoding key and ballots. Packet order was randomly rotated for the second judge. For a new comparison use an empty directory and the same four response filenames plus eight lines in briefs.txt. Run prepare before judging. Never give the key to the judges.

## Behavior and artifact

[Case-by-case record](behavior.md) — 13 of 17 original cases and 14 of 14 roadmap cases passed in this run. The misses are release blockers even aside from the blind gate. Next, request distinct evidence for duplicate inputs, mark ambiguous readings explicitly, name the retention decision and rehearse an interrupted rollback. Retest the whole suite on a fresh candidate.

The [preview source](https://github.com/jongos/Incursion/tree/preview-v0.5.0/skills/incursion) and [preview ZIP](https://raw.githubusercontent.com/jongos/Incursion/main/downloads/incursion-v0.5.0.zip) are for evaluation. The extracted text is 32,719 bytes. The archive is 17,442 bytes with SHA-256 `821a24111face1ad60703764aba793e901fdb3e383cf76ccef1623d2b1ee454d`. Leave the stable installation in place. For isolation use a separate test profile and one skill location.
