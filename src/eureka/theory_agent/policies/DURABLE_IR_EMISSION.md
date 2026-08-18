# Durable IR Emission — V12

Model narration is ephemeral; only execution-relevant deltas become durable state.

A semantic call should emit the smallest typed intermediate representation needed by downstream work:

```yaml
status: VERIFIED_DELTA | CERTIFYING_NEGATIVE | INSUFFICIENT | OPEN
obligation_id:
result_type:
result_payload:
assumption_ids: []
dependency_receipt_ids: []
source_refs: []
certificate_ref:
new_open_ids: []
uncertainty_delta:
```

Rules:
- do not copy the input, history, source excerpt, or unchanged assumptions into the output;
- do not persist rhetorical explanation, planning prose, or self-reflection unless it creates a named reusable artifact;
- proof/witness objects may be large, but store them once by artifact ID and keep only the pointer in the frontier;
- final user-facing exposition is materialized only at commit/report boundaries from durable receipts.

This is not a restriction on internal reasoning depth. It restricts only what is repeatedly carried forward.
