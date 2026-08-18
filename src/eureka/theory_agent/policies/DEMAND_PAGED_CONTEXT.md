# Demand-Paged Context

Treat the model context as an expensive working set, not the memory system.

Page types: `OBJECTIVE`, `CONSTRAINT`, `OBLIGATION`, `DEFINITION`, `PROOF_STATE`, `RECEIPT`, `SOURCE_EXTRACT`, `RECENT_DELTA`.

Always pin:
- objective + hard constraints;
- current obligation and its dependency closure;
- unresolved symbol bindings / critical assumptions;
- current proof/derivation state;
- recent state-changing delta.

Everything else is pageable by ID. A page fault retrieves only requested fields. If the same page faults twice within four model calls, pin it until the current obligation closes.

## Deterministic GC before summarization
1. Mark pages reachable from pinned roots and open obligations.
2. Sweep stale/duplicate/unreferenced working text while retaining immutable receipts.
3. Page out low-reuse pages.
4. Only if pressure remains, consider semantic compaction.

## Non-recursive checkpoints
Never repeatedly summarize an old summary into a new summary. Keep an immutable checkpoint plus append-only typed deltas:

`checkpoint_k + recent_delta_log -> checkpoint_{k+1}`

Old checkpoints stay cold and addressable. This prevents recurrent summary drift and avoids repeatedly paying to re-read already-compressed history.
