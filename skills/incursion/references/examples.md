# Synthetic examples

All source details below are fictional. The examples illustrate selected decisions.

## Rehearsal loops × document history

Fictional inputs. A musician repeats a difficult bar with a lead-in. An editor records which paragraphs changed. A speaker needs to rehearse a revised talk.

- Connect them by making a practice list of changed paragraphs.
- Change the feedback loop. When the speaker stumbles, widen the practice window by one sentence on each side of the revised passage.
- Change the unit of practice. Rehearse the transition into each edit. Show the unchanged cue, hide the revised opening, then let the speaker reveal it and mark the transition ready.

All three need edits to locate the material and loops to practice it. Without the edits, selection is manual. Without loops, the list is just a diff, the practice window cannot adapt and the cue is only text.

Choose the third if speakers lose their place entering a revision. Without history they must locate each edit. Without rehearsal they only read a diff. Neither premise supplies a recall test tied to an edit. Keep private progress by passage and revision. A later edit reopens only affected transitions. Offer a keyboard reveal and use the title as the opening cue when no earlier sentence exists. Compare missed transitions with rereading a diff. Drop the extra step if it adds time without improving recall.

## Benchlight, a shared repair queue

T1 lets a technician claim a repair after reviewing its history. T2 lets a supervisor release an abandoned claim. No automated assignment.

**A, supplied board screenshot A1, phone, role unknown.** Observed compact cards, a Reserve button and a queue grouped by urgency. The next step, successful claim, permissions, backend, timings and cost are Unknown. Inferred that scanning may be fast given the density. Test against long labels.

**B, supplied notebook B1, guide §2 and B2, fixture source notes.py lines 8–19.** Verified the guide describes a chronological log and the function filters by shop and repair ID. Unknown deployed enforcement, layout, gestures, completion time and memory. Inferred risk of long reads from the unpaged loop, possibly bounded upstream. Check caller limits.

| ID | A | B | Proposed choice | Dependency and tradeoff | Benefit and check |
| --- | --- | --- | --- | --- | --- |
| C1 | Observed A1 urgency | Unknown | Adapt into labeled ordered rows | Queue owner needs priority, loses board overview | Find urgent work, compare wrong selections |
| C2 | Unknown | Verified B1 §2 chronology | Adopt history order | Log owner needs stable sequence, older entries require paging | Reconstruct events, test ties |
| C3 | Observed A1 Reserve | Verified B2 scoped notes | Combine into review then claim | C1, C2 and server revision check, extra confirmation | Prevent stale claims, race two technicians |
| C4 | Unknown | Unknown | Reinvent release as audited supervisor action | Server role and reason required, more supervisor work | Recover abandoned work, test denied release |

C3 adds a change-aware handoff. If history changes after review, show the new entries and require renewed confirmation. Neither supplied artifact shows this loop. Compare stale claims with separate queue and log. If review adds delay without reducing mistakes, retain the conflict check and simplify presentation.

Use a workshop ledger identity with system sans 16/24 body, 24/32 headings, ink #152334 on paper #FFFCF4, 8 px spacing and text status labels. One repair ID links list and log. Below 720 px replace the side pane with a detail route and return focus to the row. Keep Claim keyboard accessible.

### Proposed claim and recovery contract

Use one app and a SQL store. No shared response cache, polling or worker. T1 follows C1 → C2 → C3. Return at most 25 history entries per cursor page with a repair revision. Every note change, claim and release advances that revision in the same transaction. On re-entry or conflict, refresh permitted state, show changes since the last review and require confirmation before retrying a changed claim.

For a claim, atomically check the technician’s current shop access, reviewed revision and vacancy. Persist a unique claim ID and one event. Show pending until the service confirms. T2 uses C4 from detail. Require a current supervisor in the same shop, the exact active claim ID, reviewed revision, abandonment evidence and a reason. Record the release and clear that claim together. The product owner must define acceptable evidence and escalation before enabling release. Silence alone never qualifies.

For both commands bind the request ID to actor, shop, operation and inputs. Reauthorize before replay, reject key reuse with different inputs and deduplicate atomically. If a reply is lost, the initiating actor reconciles with the same ID and current authorized state. Never apply an old release to the latest claim. A stale or ambiguous result requires refresh before a new decision.

Prove scoped reads first. Ship claims and recovery together only after these checks.

- Two valid claims at one revision yield one winner and one event.
- A note arrives after review. The stale claim writes nothing and the technician sees the update before reconfirming.
- The release of R1 commits but its reply is lost. Another technician claims R2. Replaying the R1 release leaves R2 intact and records no second release.
- A technician or revoked supervisor attempting release or replay receives denial with no protected details or mutation.

## Evolution under a hard boundary

A fictional editor guide E §3 verifies private draft autosave. A supplied gallery G frame 2 shows a public feed. Posting policy is Unknown. Keep autosave private. Reject automatic publication because it crosses audiences, accepting an extra explicit submit step. Defer feed synchronization until moderation rules exist. Preserve existing draft links and restore. Given a revoked editor with an open draft, submitting must create no public record. Verify server state before enabling the new route.
