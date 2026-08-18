# Hypothesis Delta Encoding

Do not keep full prose for every active hypothesis.

Maintain one incumbent plus normally one challenger. A temporary scout slot may be opened only when uncertainty is high, the frontier is stalled, and >50% search budget remains.

```yaml
incumbent_id:
challenger:
  hid:
  assumption_delta: []
  prediction_delta: []
  evidence_delta: []
  discriminating_test:
  falsifier:
```

Dormant hypotheses live as fingerprints + receipt pointers. Rehydrate full text only if promoted.

A new hypothesis may be generated only if it addresses a named unresolved uncertainty not already separated by the active set. This prevents token-heavy brainstorming without reducing the hypothesis space by target-specific priors.
