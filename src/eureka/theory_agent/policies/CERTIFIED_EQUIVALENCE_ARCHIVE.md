# Certified Equivalence Archive — V13

Different symbolic forms can encode an already-proven identical closed object, while textual hashes miss reusable work.

Maintain an e-class-like archive over **certified equality only**.

## Admission
Two closed terms/receipts may share an equivalence representative only when:
- an exact proof/solver/rewrite certificate establishes equality;
- the same assumption/context key applies;
- validity scopes and corpus/tool cutoffs are compatible.

No embedding similarity, LLM judgement, lexical resemblance, or task-specific pattern may create an equivalence edge. Conditional equalities are namespaced by their exact context key.

## Use
The representative may support closed-node cache lookup, exact common-subderivation elimination, compact durable references, and duplicate closed-state detection.

It cannot memoize `HYPOTHESIZE`, exploratory `FALSIFY`, alternative-proof search, independent review, or other open-ended operators.

This is a representation/runtime optimization, not a scientific prior.
