# Delta-Indexed Deterministic Closure — V14

Do not spend model calls repeatedly re-deriving a deterministic monotone closure that is already defined by certified rules.

## Scope
A rule may enter this engine only when its premises, conclusion and validity scope are mechanically declared and the rule has an exact certificate or built-in deterministic semantics. Heuristic scientific suggestions, abductive hypotheses, analogy, plausibility rules and target-derived shortcuts are forbidden.

For a certified monotone rule set `R` and current exact facts `F`, the controller computes the same least fixed point as ordinary repeated rule application, but propagates only the newly added delta.

`F_{t+1} = F_t ∪ Δ_t`

Only rules touched by `Δ_t` are reconsidered. This is an execution optimization of an already-defined exact closure; it may not introduce a new scientific rule or choose which open hypothesis deserves exploration.

## Safety
- uncertified rules are ignored by this engine;
- deletions/non-monotone updates fall back to the ordinary certified rebuild path;
- closure output is hash-compared against the exact rule/fact namespace;
- open operators (`HYPOTHESIZE`, exploratory `FALSIFY`, alternative proof, independent review) never become closure rules.

The optimization changes rule-firing work, not the fixed point.
