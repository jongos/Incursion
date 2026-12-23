# Architecture from operations

Start with one essential write and the next useful read. Trace a cold start, unchanged repeat, edit, concurrent edit, revoked permission and interrupted retry. For read-only products substitute the upstream refresh. Extend to other operations where responsibilities differ. Map each accepted capability to its owning module and test. Mark unused layers unnecessary and explain the trigger for adding them.

- Frontend owns navigation, form state, local validation, rendering bounds and honest pending/error states. Distinguish optimistic feedback from authoritative completion.
- Specify backend commands and queries or local equivalents with actor, inputs, validation, scoped result, pagination, errors and retry semantics. Enforce object and field access at the trusted boundary on every operation including exports and jobs. Keep invariants together in a transaction.
- Sketch entities, keys, relations, tenancy, lifecycle, owner, source of truth, revisions and deletion rules. Define role × action × object grants, default denial, audit needs and revocation behavior.
- Choose storage by durability, query and restore needs. Define synchronization direction, tolerated staleness, duplicate suppression, ordering, conflict resolution and offline policy. Preserve unsent work only where permitted. Explain what revocation cannot recall.
- Begin with bounded direct reads. If caching is justified, define identity and authorization scope, key, version, expiry, eviction and invalidation after writes or role changes. Test cross-tenant isolation. Avoid caching sensitive results if reuse cannot be made safe.
- Keep short work inline. For justified background work specify trigger, durable ownership, checkpoint, deduplication, permission recheck, concurrency, timeout, retry ceiling, cancellation and operator recovery. Handle partial success without repeating side effects.
- Identify deployment units, configuration and secret boundaries, migrations, health signals, backup and restore objectives, rollback and compatibility. Prefer existing runtime and one deployable unit until isolation, scaling or reliability demands more. Separate a deployment plan from permission to execute it.

For each path show the expensive step, what repeats, which work disappears on reuse, and what must be recomputed. Compare alternatives under the same workload and failure cases.

For handoffs, specify whose view is current, which edits invalidate review, who resolves a lost reply and what re-entry reveals. Bind reversals to the original operation and resource version. Test retry after reassignment and after access revocation. Require an explicit owner and evidence for abandonment or escalation.
