# Anytime Verification Controller — V13

Fixed-size verification wastes samples when a stochastic empirical check is clearly far from a release threshold.

For bounded repeated verifier observations, use a time-uniform confidence procedure so sampling may stop at a data-dependent time without invalidating the declared error budget.

## Scope
Allowed only when the verifier contract explicitly declares supported stochastic assumptions, target quantity/threshold, error budget `alpha`, and a maximum sample/tool budget.

Return:
- `CERTIFIED_PASS` only when a valid lower bound clears the threshold;
- `CERTIFIED_FAIL` only when a valid upper bound is below the threshold;
- otherwise `CONTINUE` / `INCONCLUSIVE`.

Never turn `INCONCLUSIVE` into scientific rejection. Near-boundary cases receive the full budget or the next verifier grade.

This allocates samples after a hypothesis/test is already defined; it may not change which scientific hypotheses are generated or explored.
