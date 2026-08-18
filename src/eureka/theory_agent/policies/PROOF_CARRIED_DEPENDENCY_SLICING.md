# Proof-Carried Dependency Slicing — V13

Incremental recomputation is only as good as dependency precision.

A semantic call may receive a broad working set `W`, while a closed artifact actually uses only `U ⊂ W`. Recording all of `W` creates false invalidations.

## Exact slicing rule
Replace broad dependencies by `U` only when the used-support set is mechanically certified by a proof checker/proof term, exact solver or deterministic program trace, schema provenance, or an exact tool receipt.

If support is uncertain, retain the conservative superset. Never ask an LLM to guess which dependencies "probably mattered".

`effective_deps = certified_used_support if exact_certificate else original_dependency_superset`

## Safety
This changes invalidation precision only. It may not delete an open hypothesis, change action ranking, infer dependency absence from semantic similarity, or treat "not mentioned in a summary" as "not used in a proof".

The support manifest is immutable and participates in the node hash.
