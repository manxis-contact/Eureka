# Tool Result Minification V11

Raw tool/web outputs never become resident context. At the tool boundary, compile them into immutable source receipts:
`source_id, claim_ids_updated, exact_scope, relevant_fields/extract_ids, provenance, cutoff, contradiction_flag, exhaustion_signature`.

The same source receipt can satisfy multiple obligations without text duplication. Re-open raw material only when a current obligation names a missing field that is absent from the receipt.

Before a tool call, coalesce compatible missing-fact requirements by `(source_scope, cutoff, tool_class)`. Repeated paraphrased queries are rejected by semantic/query signature unless evidence changed.
