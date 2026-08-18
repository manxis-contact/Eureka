# Compiled Frugal Discovery Loop V11

`compile objective -> select ready obligation -> compile CallSpec -> resolve PROGRAM/CACHE/PAGE/TOOL_BATCH without deep model -> MODEL only if semantic uncertainty remains -> emit delta -> patch state -> GC/page/compact at a safe boundary -> commit or repeat`

Hard rules:
- no model call when an exact runtime transition can produce the same receipt;
- no action without `obligation_id` + `expected_delta_type`;
- no full-history merge or recursive summary rewriting;
- no repeated search under the same exhaustion signature;
- no hard prune from low plausibility/novelty/cheap noisy signals;
- no new hypothesis unless it separates a named unresolved uncertainty;
- no subagent without a bounded lease and positive coordination value;
- no extra synthesis pass if typed receipts already determine the state update.
