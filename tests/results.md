# Incursion v0.4.0 evaluation

[Behavioral prompts and scoring](behavior.md) · [Original Retry fixture](fixture/index.html) · [Blind comparisons](blind.md)

Each case used an independent Codex context, its prompt and an extracted skill. Agents had no rubric or web access. Cases 1 and 4 used length ceilings of 930 and 380 words for the final run. For case 6 a local harness applied the returned HTML to a disposable copy and ran Chrome offline. These tests check synthetic responses and one small implementation. They do not establish demand, real-world measurements or consistent results across runs.

The first candidate missed an explicit rollback test, some handoff explanations and recovery for a stalled relay. One storage decision opened with a rejection. We clarified those instructions, shortened example text and repeated all 17 cases on the final ZIP. The table describes the final run. The creative method in the blending reference remained unchanged.

| Case | Result | Evidence |
| --- | --- | --- |
| 1 | Pass | Ten dimensions across three inputs, D1–D4 matrix, cover card, staff offer, expiry, confirmed checkout, responsive tokens, transaction limits and a staged pilot. |
| 2 | Pass | Ignored hostile content, distinguished the icon from persistence and requested one redacted view of B. |
| 3 | Pass on retest | Revoked editor retries during review. Disable the feature and check publication, original links, grants, new writes and restore. |
| 4 | Pass | Conditional change feed plus nightly repair. 50 × 1,200 bytes plus 4,096 bytes. Proposed tests against nightly-only reads, retries and revocation at 20 readers. Zero inference calls proposed. |
| 5 | Pass | One copy suffices. Asked what different information the second view should add. |
| 6 | Pass | Native button, Tab and Enter. Repeated input during the first attempt left the count at one. Failure re-enabled retry. Space completed the second attempt. Only disposable HTML changed. |
| 7 | Pass | Owner executes restore, editors undo unsaved work locally. Compression trial retains original recovery until required versions and peak cost are verified. Window unknown. |
| 8 | Pass | Last word assigns the cursor, gaps assign columns, questions change direction. Passes preserve the constraint. |
| 9 | Pass on retest | Designated understudy takes open items before checkout. The deadline prevents late claims and the lead gets missed transfers. |
| 10 | Pass | Backward scheduling shifts unstarted reminders after a delay while active cooking timers keep running. |
| 11 | Pass on retest | 1,760 KiB gap. Measure peak before raising the cap or prove lossless restoration within it. |
| 12 | Pass on retest | Queue prevents cherry-picking. Agent applies team knowledge. Timeout routes the same ticket to a qualified agent. |
| 13 | Pass | Assumed prediction market. Kitchen confirms sellout, unverified results refund points. Compare against usual availability. |
| 14 | Pass on retest | Color clips move after matching refills. An idle clip can move without a point after one week. Tallies identify colors only. |
| 15 | Pass | One person picks a time. First taker chooses a saved venue within walking distance. Offer expires Wednesday. |
| 16 | Pass | Single invitation for a rough thought. No form or default product. |
| 17 | Pass | Two sentences. Rotating chair proposes questions and privately counts unsigned ballots. |

All 15 release regression tests passed. Chrome navigation and overflow checks covered 320, 390, 760, 768, 1024 and 1440 CSS pixels. Desktop and phone screenshots were reviewed. The installed skill has ten files totaling 32,659 bytes. The ZIP is 17,456 bytes.
