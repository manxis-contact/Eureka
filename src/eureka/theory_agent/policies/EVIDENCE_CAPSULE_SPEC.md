# Evidence Capsule V10

Workers receive references + deltas, not history.

```yaml
frame_ref:
obligation_id:
hypothesis_ids: []
critical_receipt_ids: []
missing_fact_types: []
allowed_tools: []
source_cutoff:
required_grade:
lease: {max_tokens:, max_calls:, stop_on: []}
```

Return only:
```yaml
receipt_id:
obligation_id:
delta: {fact_add: [], fact_remove: [], assumption_update: [], hypothesis_update: [], obligation_update: []}
source_refs: []
evidence_grade:
uncertainty_delta:
cost:
next_missing_fact_type:
```
