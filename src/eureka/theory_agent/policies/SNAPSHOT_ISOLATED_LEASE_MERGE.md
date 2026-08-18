# Snapshot-Isolated Optimistic Lease Merge

Independent workers read an immutable frontier snapshot and return typed deltas. They do not copy or mutate the parent frontier.

Each lease records:
- `snapshot_root`
- exact `read_set`
- exact `write_set`
- `obligation_id`
- `proof_state`
- output delta/certificate.

A stale lease may commit without rerun only if every change since its snapshot is disjoint from both its read and write sets:

`ChangedSince(snapshot) ∩ (read_set ∪ write_set) = ∅`.

Otherwise rebase/re-execute **only that conflicting lease** against the current snapshot. Same-proof-state work remains sequential unless a separate exact commutativity certificate exists.

## Safety
- No last-writer-wins semantic merge.
- No LLM conflict guessing.
- No heuristic merge of two theory claims.
- Open scientific action selection is unchanged; this policy only validates whether a previously chosen independent lease can reuse its result.
- Commit order is deterministic for replay.

This is optimistic concurrency for runtime state, not speculative scientific pruning.
