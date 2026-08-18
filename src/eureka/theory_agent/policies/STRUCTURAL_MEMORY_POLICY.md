# Structural Memory Policy V11

Memory is an addressable event/state store, not transcript replay.

Persist immutable: obligation transitions, claim/assumption fingerprints, evidence receipts, proof-state checkpoints, negative/exhaustion receipts, source provenance, action/query signatures, costs, page-fault history, compaction manifests.

Active memory is demand-paged from roots: objective constraints + current obligation dependency closure + current derivation + recent state-changing delta. Invalid/closed branches remain cold.

Evaluation-only trajectories and externally scored artifacts are stored separately from runtime state and cannot alter priors, routing, compression, model-tier calibration, or caches.
