# Semantics-Preserving Efficiency Contract — V12

The safest way to improve token efficiency without changing the scientific prior is to optimize **representation and execution redundancy**, not the scientific prior.

Let `pi(a | s)` be the scientific action policy for an open epistemic state `s`. Any efficiency optimization `E` must satisfy one of two conditions:

1. **Policy-preserving**: when no mechanically certified reuse/prune applies,
   `pi_E(a | s) = pi(a | s)`.
   Prompt layout, paging, prefix caching, delta emission and controller-side bookkeeping belong here.

2. **State-equivalent substitution**: if work is skipped, the reused receipt must be mechanically equivalent to recomputation under the same exact dependencies and requested grade.

Therefore an efficiency feature may not:
- add a discovery-specific trigger;
- alter hypothesis priors because of an external evaluation outcome;
- hard-delete an open scientific path on a learned plausibility guess;
- memoize an open-ended search operator whose repeated execution can produce a different scientific object.

Track token/latency savings separately from changes to scientific-policy quality. A speedup that changes the open-state policy is an algorithmic change and must pass the method-provenance gate; it cannot be smuggled in as a systems optimization.

## V13 closure-only reuse
- **Certified equality** may merge closed representations only under an exact context-specific certificate.
- **Proof-carried dependency slicing** may remove dependencies only when exact support is mechanically known.
- **Anytime verification** may stop stochastic sampling only with a valid time-uniform certificate; inconclusive outcomes fall back to the original budget.
- **Witness reduction** occurs only after a witness exists and each reduction is exact-verifier checked.

These mechanisms must leave the open scientific action policy unchanged.


## V14 exact-runtime extensions
- A pre-defined **certified monotone closure** may be evaluated delta-wise instead of by full rescans, provided the fixed point is identical.
- **Exact structural sharing** may intern immutable byte/term-identical blocks; provenance records remain distinct.
- **Common subderivation elimination** applies only to closed deterministic/idempotent nodes with exact matching dependencies/configuration.
- Exact immutable source blocks may be parsed once per `(content hash, parser, schema)`; semantic summaries and open research judgements are never reused this way.

None of these mechanisms may modify open action scores, add scientific rules, or suppress alternative stochastic/open-ended calls.
