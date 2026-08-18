# Scientific Incremental Build Graph — V12

Treat verified scientific work like an incremental build, not a transcript that must be recomputed.

Each durable node is addressed by a dependency fingerprint:

`node_key = H(operator_contract, normalized_payload_hash, dependency_receipt_hashes, corpus_cutoff, tool/model configuration, verification_grade)`

The graph stores immutable receipts and edges from inputs to derived outputs.

## Rebuild rule
A closed node is reusable only when:
- every dependency hash is unchanged;
- corpus/tool/model configuration required by the node is unchanged;
- its receipt remains within validity scope;
- the requested operation is declared reusable.

If an input changes, mark only descendants dirty. Unrelated verified subgraphs remain valid.

## Discovery-safety rule
Do **not** memoize open-ended scientific search merely because the prompt looks the same. Repeated `HYPOTHESIZE`, exploratory `FALSIFY`, alternative-proof search, independent review, or open-ended experiment design may intentionally seek a different result.

Automatic reuse is restricted to mechanically safe classes such as:
- deterministic program transitions;
- immutable source/tool receipts;
- schema-validated extraction receipts;
- already certified facts/proof obligations whose exact dependencies are unchanged;
- explicit idempotent subcontracts.

A request for an alternative witness/proof/hypothesis creates a distinct node identity and cannot be satisfied by the old receipt.

## Benefit
Branch merges and revisits no longer require re-reading or re-proving clean subgraphs. The controller invalidates and rebuilds only what the changed evidence can affect.

## Proof-carried support precision — V13
The working set is not automatically the dependency set. A closed node may replace its broad dependency superset with a smaller support set only when a proof/tool/schema certificate enumerates the exact inputs actually consumed. Otherwise retain the conservative superset.

Certified-equivalent closed dependency receipts may be represented by the same context-scoped equivalence representative, but open-ended scientific operators remain distinct.
