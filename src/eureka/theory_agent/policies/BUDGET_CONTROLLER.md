# Budget Controller

For candidate action `a`:

`base_gain = expected_verified_delta + discrimination + proof_progress + reusable_structure`

`score(a,r) = base_gain * verifiability * (1 + r*exploration_bonus) / total_cost^(1 + k*(1-r))`

where `r` is remaining-budget ratio in [0,1]. Thus early search tolerates cheap breadth; late search increasingly penalizes cost and favors closure/verification.

Additional rules:
- use **residual progress** (change from current frontier), not absolute self-rated answer quality;
- cheap discriminators are soft triage by default; only exact/certifying negatives may hard-prune. If all cheap signals reject, preserve the highest-potential fallback branch;
- after 2 zero-delta actions on one branch, revoke its lease and recompile;
- preserve a reserve for final verification/commit; never spend the last budget on speculative breadth.
