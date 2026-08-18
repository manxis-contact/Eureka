# Certified Provenance Basis

Purpose: reduce closed-artifact replay/reverification context without changing open scientific search.

For a closed claim `c`, store one or more **mechanically certified support sets**:

`Supports(c) = {S1, S2, ...}`

A support may be admitted only when a proof checker, solver trace, deterministic tool trace, schema provenance record, or other exact verifier certifies that the claim is derivable from that support under the recorded context/configuration.

At replay/reverification time, the controller may choose the cheapest currently valid certified support:

`S* = argmin_{S in Supports(c), S subseteq ValidReceipts} page_in_cost(S)`.

If no certified support remains valid, the node is dirty and must rebuild. The controller must never invent a smaller support from LLM judgment.

## Discovery-safety boundary
- Allowed for: closed replay, deterministic rebuild, verification, proof reconstruction, exact tool-result reconstruction.
- Forbidden for: `HYPOTHESIZE`, exploratory `FALSIFY`, alternative-proof search, independent review, novelty/scouting, or any operator where additional evidence may change what is discovered.
- Keep all certified alternative supports in cold provenance storage; choosing one cheap support for a closed replay does not delete alternatives.
- Provenance identity and source cutoff remain attached to each receipt.

This is a context/rebuild optimization, not a scientific prior.
