# Exact Source Block Store — V14

Immutable source bytes should be parsed once, not once per branch/query.

The runtime stores exact content blocks by cryptographic content hash. A source receipt separately records URL/document identity, publication/snapshot time, cutoff, parser/schema version and provenance. If two source receipts contain the exact same block bytes, the physical block may be shared; provenance is never merged.

Schema-validated deterministic parsing/extraction can be reused only when `(content_hash, parser_version, schema_hash)` is identical. Semantic summaries, relevance judgements and research conclusions are not source-cache entries.

Near-duplicate documents remain separate unless an exact certified transformation proves equivalence for the requested deterministic operation.
