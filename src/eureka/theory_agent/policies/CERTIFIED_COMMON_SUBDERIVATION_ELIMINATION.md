# Certified Common-Subderivation Elimination — V14

When two closed derivations request the same deterministic subcomputation under the same exact dependencies/configuration, evaluate it once and reuse the certified result.

`subkey = H(operator, normalized_payload, exact_dependency_hashes, context, runtime_config, verification_grade)`

Reuse is permitted only if the subcomputation is closed/idempotent and `result_reusable(...)` already permits it. The optimization is global across branches inside the same compatible cache namespace.

It is forbidden for open-ended generation, exploratory falsification, alternative proofs, independent review, experiment design or scouting. Two calls that merely *look similar* are not common subderivations.

This extends the incremental build graph from node-level invalidation to exact closed-subgraph sharing.
