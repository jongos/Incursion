# Synthetic examples

All source details below are fictional. The examples illustrate selected decisions.

## Benchlight, a shared repair queue

T1 lets a technician reserve a repair after reviewing its history. T2 lets a supervisor release an abandoned reservation. No automated assignment.

**A, supplied board screenshot A1, phone, role unknown.** Observed compact cards, a Reserve button and a queue grouped by urgency. The next step, successful reservation, permissions, backend, timings and cost are Unknown. Inferred that scanning may be fast given the density. Test against long labels.

**B, supplied notebook B1, guide §2 and B2, fixture source notes.py lines 8–19.** Verified the guide describes a chronological log and the function filters by shop and repair ID. Unknown deployed enforcement, layout, gestures, completion time and memory. Inferred risk of long reads from the unpaged loop, possibly bounded upstream. Check caller limits.

| ID | A | B | Proposed choice | Dependency and tradeoff | Benefit and check |
| --- | --- | --- | --- | --- | --- |
| C1 | Observed A1 urgency | Unknown | Adapt into labeled ordered rows | Queue owner needs priority, loses board overview | Find urgent work, compare wrong selections |
| C2 | Unknown | Verified B1 §2 chronology | Adopt history order | Log owner needs stable sequence, older entries require paging | Reconstruct events, test ties |
| C3 | Observed A1 Reserve | Verified B2 scoped notes | Combine into review then reserve | C1, C2 and server revision check, extra confirmation | Prevent stale claims, race two technicians |
| C4 | Unknown | Unknown | Reinvent release as audited supervisor action | Server role and reason required, more supervisor work | Recover abandoned work, test denied release |

C3 adds a change-aware handoff. If history changes after review, show the new entries and require renewed confirmation. Neither supplied artifact shows this loop. Compare stale claims with separate queue and log. If review adds delay without reducing mistakes, retain the conflict check and simplify presentation.

Use a workshop ledger identity with system sans 16/24 body, 24/32 headings, ink #152334 on paper #FFFCF4, 8 px spacing and text status labels. One repair ID links list and log. Below 720 px replace the side pane with a detail route and return focus to the row. Keep Reserve keyboard accessible.

Propose one app and SQL store. T1 uses C1 → C2 → C3. GET history by cursor, 25 entries maximum. POST reservation checks membership, expected revision and vacancy atomically. Return conflict and reload on mismatch. T2 uses C4 from detail, appending a release event in the same transaction. No shared response cache, polling or worker. First prove scoped reads, then ship reservation and recovery together after race and denial tests. Given two valid callers at the same revision, when both reserve, exactly one succeeds and one event persists. A technician attempting release gets denial with no change.

## Evolution under a hard boundary

A fictional editor guide E §3 verifies private draft autosave. A supplied gallery G frame 2 shows a public feed. Posting policy is Unknown. Keep autosave private. Reject automatic publication because it crosses audiences, accepting an extra explicit submit step. Defer feed synchronization until moderation rules exist. Preserve existing draft links and restore. Given a revoked editor with an open draft, submitting must create no public record. Verify server state before enabling the new route.
