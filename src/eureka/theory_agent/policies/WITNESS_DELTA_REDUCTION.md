# Witness Delta Reduction — V13

Once an exact counterexample/witness exists, future reasoning should not repeatedly carry irrelevant payload.

If the witness has a deletable discrete structure and an exact deterministic verifier, apply delta-debugging-style reduction to find a smaller property-preserving witness.

## Guard
Run only after discovery of a valid witness and only if:
- the verifier is exact/deterministic;
- every candidate reduction is rechecked;
- the original witness remains immutable in cold storage;
- expected downstream context/tool savings justify reduction cost.

A reduced witness is a representation of the same certified phenomenon, not evidence for a different theory. Without an exact verifier, do not shrink semantically with an LLM.
