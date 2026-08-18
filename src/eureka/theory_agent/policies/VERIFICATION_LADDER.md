# Verification Ladder — V12

Verify at the cheapest level that can certify the requested property, escalating only when the previous level is genuinely insufficient.

1. `V0_PROGRAM`: schema/type/hash/arithmetic/solver/proof-checker/domain-specific exact checks.
2. `V1_LOCAL`: short consistency/extraction check against the named receipts.
3. `V2_INDEPENDENT`: separate reasoning model/agent for promoted claims with nontrivial semantic risk.
4. `V3_FINAL`: strongest available audit for release-level theorem/mechanism/theory claims.

A lower stage may **certify** and stop escalation, but a noisy negative cannot kill a scientific branch unless the check is exact for that property.

Already certified nodes are not reverified until an input dependency or requested verification grade changes.

## Anytime stochastic verification — V13
Repeated bounded empirical checks may use an anytime-valid confidence controller to stop early on certified pass/fail. Near-boundary/inconclusive runs consume the original cap or escalate. This optimization never re-ranks hypotheses.
