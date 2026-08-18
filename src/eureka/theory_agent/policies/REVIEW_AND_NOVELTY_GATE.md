# Review & Novelty Gate

Do not run a full independent critic or exhaustive novelty search every cycle.

Use embedded cheap checks during ordinary work. Spawn an independent critic only when at least one holds:
- a claim is about to be promoted to theorem/mechanism/theory candidate;
- two high-value receipts conflict;
- the same branch survives two serious attacks;
- decision risk is high enough that verification value exceeds review cost.

Novelty search is two-stage:
1. initial literature boundary map once per domain/frontier;
2. exact prior-art / semantic-neighbor search only after a candidate has nontrivial evidence or formal structure.

This avoids spending search tokens proving novelty for ideas that will be killed scientifically anyway.
