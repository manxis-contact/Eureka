# Fanout Prefix Factorization

When several already-approved independent leases start from the same immutable snapshot, compile their model packets as:

`shared_prefix(snapshot, objective, hard_constraints, operator_contract_if_common) + branch_suffix(lease, local_working_set_delta)`.

The logical prompt seen by each branch is unchanged. If the backend supports exact prefix/KV caching, materialize the shared prefix once and reuse its cache handle. If caching is unavailable, execute the same logical prompts normally.

Rules:
- only exact byte-identical prefixes are shared;
- no semantic/embedding prefix merging;
- cache availability may never change scientific routing or action ranking;
- provenance/cutoff namespaces are part of the prefix cache key;
- branch-specific evidence stays in the suffix.

This reduces repeated physical prefill/serialization across independent fanout without reducing hypothesis diversity.
