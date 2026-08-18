# Exact Structural Sharing / Hash-Consing — V14

V13 can share certified-equivalent closed objects. V14 additionally avoids storing the same **exact immutable substructure** repeatedly.

Every immutable artifact block is content-addressed by `H(type || bytes)`. Multiple receipts may point to one physical block while retaining separate provenance/cutoff metadata. Near-duplicates remain distinct.

Allowed objects include exact source blocks, proof-term subtrees, solver traces, schema-validated parse blocks and deterministic program outputs.

## Hard boundary
Structural sharing is byte/term exact. Embedding similarity, LLM semantic judgement or approximate near-duplicate detection cannot create a sharing edge. Sharing storage does not merge open scientific trajectories, random seeds, reviewer identities or alternative-search nonces.

This is analogous to common-subexpression elimination/hash-consing for immutable values: one representation, many exact references.
