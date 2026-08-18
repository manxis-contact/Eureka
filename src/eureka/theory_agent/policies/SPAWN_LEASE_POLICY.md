# Spawn / Lease Policy

Default = one continuous agent. Spawn only if work is conditionally independent and projected value exceeds coordination overhead.

Every worker lease contains:
`obligation_id, expected_delta_type, input_receipt_ids, max_tokens, max_calls, deadline_boundary, stop_on`.

Do not spawn when:
- workers share the same proof/derivation state;
- one result is prerequisite for another;
- the job is mainly synthesis;
- payload duplication + merge cost is comparable to expected work;
- the parent cannot state what receipt would justify the branch.

Fanout is normally <=3. Merge typed deltas only.
