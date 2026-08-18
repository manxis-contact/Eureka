# Hypothesis Search Policy V10

Maintain a compact active pool: normally `incumbent + structurally different challenger`; expand to at most 4 only when route entropy is high and budget is ample. Other candidates stay cold and can be revived by evidence.

Cycle: `generate -> cheap criticize -> discriminate/test -> update -> recombine if useful`.

Score only target-agnostic quantities: coverage, discriminability, evidence consistency, assumption burden, description length, expected next-evidence value, verification tractability, and literature novelty after the scientific candidate survives initial tests.

Near-isomorphic candidates share one representative. A rotating challenger slot prevents the active pool from collapsing to one ontology. 
