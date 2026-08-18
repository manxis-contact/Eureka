# Operator Card Compiler — V12

`OPERATOR_CARDS.yaml` is a controller registry, not resident/model-visible context.

For each `mode=MODEL` call, inject exactly one selected card:
`operator_code + compact instruction + requested output type`.

Never inject the full operator registry, routing policy, model-tier policy, or unused schemas. The controller validates that the selected operator is generic and admitted by the method-provenance policy.
