# Lossless Action Pruner

Hard-prune before model invocation only when the action is mechanically identical/redundant or impossible. Equal output types are not sufficient evidence of equivalence.

Allowed hard eliminations:
1. exact duplicate action signature under unchanged evidence;
2. same canonical state already visited with no stronger evidence (transposition merge);
3. prerequisite/dependency is unsatisfied;
4. requested fact/tool result is already present in a valid cache receipt;
5. identical search scope has an unexpired exhaustion receipt and evidence has not changed;
6. an action cannot affect any open obligation by its declared delta type;

Never hard-prune because a model predicts low novelty, low plausibility, low elegance, or weak cheap-test signal.
