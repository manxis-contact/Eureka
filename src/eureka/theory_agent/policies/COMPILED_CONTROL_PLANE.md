# Compiled Control Plane V12

Principle: **routing, dependency tracking, cache validation and context assembly are not scientific reasoning**. Compile the execution state before every semantic call into one minimal `CallSpec`.

```yaml
call_spec:
  obligation_id:
  mode: PROGRAM | CACHE | PAGE | TOOL_BATCH | MODEL
  operator_code:
  expected_delta_type:
  semantic_payload_hash:
  dependency_receipt_hashes: []
  working_set_page_ids: []
  stable_prefix_key:
  model_tier: T0_PROGRAM | T1_LIGHT | T2_REASON | T3_VERIFY
  max_tokens:
  max_tool_calls:
  stop_on: []
```

Before model invocation the controller performs:
- obligation dependency readiness;
- content-addressed incremental-build lookup and dirty-node propagation;
- exact action/query dedupe and transposition merge;
- valid receipt/cache/exhaustion lookup;
- working-set demand paging and GC;
- compatible retrieval/query coalescing;
- stable-prefix assembly for optional backend KV/prompt-cache reuse;
- cheapest-sufficient model and verification-stage routing;
- budget reservation, lease expiry and commit eligibility.

An LLM is invoked only for irreducible semantic uncertainty.

## Lossless scientific policy
Hard pruning/reuse must be mechanically justified. Open-ended hypothesis generation, exploratory falsification, alternative-proof search and independent review are not memoized merely because inputs repeat. Cache availability must never alter the scientific decision policy.
