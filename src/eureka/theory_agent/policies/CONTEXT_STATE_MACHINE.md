# Context State Machine V11

The runtime owns context selection; the model receives only a compiled working set.

Levels:
- **PINNED/L1**: objective constraints, current obligation, dependency closure, unresolved bindings, current derivation, recent state-changing delta.
- **PAGEABLE/L2**: active/warm receipts and source extracts addressable by ID.
- **COLD/L3**: full tool outputs, dormant hypotheses, closed/failed branches, immutable checkpoints.

Operations: `PAGE_IN(id, fields)`, `PAGE_OUT(id)`, `PIN(id)`, `UNPIN(id)`, `GC()`, `CHECKPOINT()`, `ROLLBACK(checkpoint_id)`.

Run deterministic mark-and-sweep GC before semantic compression. Repeated page faults pin a page temporarily. Semantic compaction is boundary-only and passes `COMPACTION_INTEGRITY_GATE`; never recursively summarize an old summary.
