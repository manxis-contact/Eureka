# Model Routing Policy V11

Choose the **cheapest sufficient tier per compiled CallSpec**, not per user task and not by a small->large cascade.

- `T0_PROGRAM`: deterministic state/cache/schema/hash/arithmetic/provenance/dependency transitions.
- `T1_LIGHT`: short extraction, source triage, low-coupling consistency checks.
- `T2_REASON`: hypothesis construction, nontrivial derivation, counterexample design, ambiguous evidence synthesis.
- `T3_VERIFY`: finalist theorem/proof/mechanism audit or high-stakes adjudication.

Persistent tier priors may be calibrated only on unrelated generic execution-verified tasks. During a target/blind run, the router may adapt ephemerally to typed `INSUFFICIENT(reason, missing_capability)` or verified-success receipts, but that experience is not written into persistent priors.

Escalate at most once per obligation. If a task is already known from generic calibration to require deep coupled reasoning, direct-route to T2/T3 and avoid duplicate cheap passes.
