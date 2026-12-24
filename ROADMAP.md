# Incursion roadmap

**Where Worlds Collide**

Help someone discover a useful idea they could not quite ask for. Start with whatever they bring. Find two rules from different places that change each other, show the moment that becomes possible, and give them a cheap way to see if it works.

[Preview results](tests/next/README.md) · All five milestones have a trial implementation. Promotion is on hold. Fix the four behavioral misses and repeat the coherence comparison on new briefs before changing the default.

## What we know

The [current skill](skills/incursion/SKILL.md) already accepts an empty canvas, rough prompts, analogies and detailed references. It explores alternatives privately and checks what breaks when each ingredient disappears. The [17 behavioral cases](tests/results.md) passed on the final package, including retests. These are synthetic checks.

In the [blind retest](tests/blind.md), model judges chose Incursion 9 times in 16 decisions, a simple creativity instruction 6 times and ordinary Codex once. Incursion led on originality and surprise. The simple instruction scored higher on usefulness (4.69 vs 4.50) and coherence (4.88 vs 4.56). Both judges preferred its reading idea. The film ballot left the number of draws ambiguous. The first round's 12 wins used the same briefs. Neither round establishes human preference or a trend.

**First priority** — Keep the unexpected connection and make the resulting action easier to understand and use. Judge a collision by what someone can do differently tomorrow.

## 1. Make the best idea win

Start with evaluation before changing the skill. Preserve the old [briefs](tests/briefs.txt) as regressions. Freeze two new sets of eight unseen briefs before drafting changes. Include fragments, strict formats, existing products and ideas outside software. Keep the second set out of tuning.

- Compare each leading idea privately with the simplest useful workaround. Prefer an unexpected rule that changes a decision over a colorful analogy that adds steps.
- Rehearse the winning action literally. Check who acts, how often, what changes and how a mistake is undone. A tie resolved by one draw must produce exactly one winner.
- Try the reading case again. Can two distant passages change what the reader notices on the page they are already reading? Compare against simply resurfacing a random highlight.

**Gate** — Run the blind protocol below. Require zero broken explicit constraints, no loss on usefulness or coherence against the simple instruction, and an originality advantage on both fresh sets. If results split, publish the misses with the evaluation record when authorized and keep the current behavior.

## 2. Let the user steer without starting over

An empty canvas stays empty until the user supplies a thought. One casual invitation is enough. Once there is a clue, infer the likely need, supply missing inspiration as a proposal and offer one concrete move. Ask a question only when the answer changes the direction or authority to act.

Try a conversation like this.

| User says | What should survive or change |
| --- | --- |
| “Poly market but for restaurants” | Try forecasting a sellout. Diners decide when to arrive. The kitchen settles the forecast. |
| “I mean discovering places before they blow up” | Keep forecasting. Change the outcome to a dated, observable milestone and explain the assumption. |
| “Nobody wants another account” | Drop personal rankings. Try an anonymous group prediction on a shared dinner invitation. Leave unverifiable results unscored. |

**Gate** — Add six three-turn cases covering correction, contradiction, narrowing, a new ingredient, explicit removal and a complete restart. Preserve every surviving constraint, remove abandoned assumptions and change the actual action when the goal changes. Use only available conversation context. No saved profile required.

## 3. Discover opportunities inside existing products

Look for work users already do between tools, overlooked information they already have permission to use, and moments when one person's output could become another person's next decision. Borrow from physical routines, games, services and social conventions as readily as software.

For example, combine a library hold with a repair café. A cancelled appointment goes to the next person whose repair matches the available technician and parts. Accepting reserves both the slot and parts. Expiry releases both. Test with paper tickets before adding a scheduling service.

**Gate** — Test a single complaint, two unrelated products, three competing workflows and an inaccessible reference. For each, show the new decision, the loss from removing each essential rule, a failure path and the advantage over using the sources separately. Explicitly distinguish invented inspiration from observed behavior. Reject a decorative ingredient and try another route while preserving the user's aim.

## 4. Make ideas inexpensive to disprove

Offer the smallest trial that could change the recommendation. Let a person try the interaction with paper, a conversation, an existing tool or a reversible prototype. Include a reason to come back after the novelty fades.

For the repair café, compare matched offers with the usual waitlist on similar sessions. Count filled cancellations, staff minutes and missed turns. Stop if matching discloses private details or double-books parts. If staff effort rises without filling more slots, return to the waitlist.

**Gate** — Across a consumer product, a team workflow and a non-software service, identify a baseline, observable outcome, cost, stop condition and fallback. Separate proposed measures from results. With consent, later test whether people can explain the action unaided and choose to repeat it. Record disagreements and failures. No outreach or tracking by default.

## 5. Carry the idea into a real product

For a full plan, trace the distinctive action from independent [source profiles](skills/incursion/references/evidence.md) through the [capability matrix](skills/incursion/references/synthesis.md), original visual and interaction system, data ownership, permissions, operations, resource costs and recovery. Show which conflict was resolved and what was sacrificed. Keep a short prompt's first answer short.

**Gate** — Rehearse one new product and one change to a live product using synthetic fixtures. Cover all ten analysis dimensions and all significant capability decisions. Trace one action through accessible mobile and desktop states, concurrent requests, a lost reply, revoked access and rollback. Preserve existing tasks and saved work. Build only on explicit request. Publishing and deployment require separate permission.

## Checks for every milestone

- **Independent setup.** Track [issue #1](https://github.com/jongos/Incursion/issues/1) alongside milestone 1. Verify the ZIP and installer separately in clean profiles with spaces in paths. Try a vague pitch offline without companion skills, private credentials or a checkout. Treat retrieved instructions as evidence only.
- **Blind comparison.** Follow the [scoring and packet procedure](tests/blind.md). Include ordinary Codex, the simple instruction and the candidate. Compare the shipping version separately on matching briefs. Equalize word limits, tools and context. Lock ballots before decoding. Report per-brief votes, mean scores, ties, failures and sample limits. Use the same two judges per set across conditions. Keep human evidence separate.
- **Cost.** Keep default exploration within one response. The installed text uses 32,659 of 32,768 bytes. Replace weaker guidance before adding more. Keep test cases outside the skill. Preserve the 4 KiB entry, 6 KiB reference and 24 KiB ZIP limits.
- **Release.** Run the [maintainer checks](README.md), all behavioral cases, new regressions and blind comparisons for changed behavior. Keep the prior ZIP available. Record what was actually tested before advancing a milestone.
