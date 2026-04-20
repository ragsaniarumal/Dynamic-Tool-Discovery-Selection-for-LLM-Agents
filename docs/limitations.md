# Limitations

- The committed trajectories are controlled and synthetic rather than production logs.
- The default tool retriever is lexical; dense retrieval is an extension point, not a committed benchmark result.
- Semantic argument correctness is only partially observable from schemas.
- The recovery planner emits a corrected tool call but does not host a foundation model itself.
- End-to-end task-success values are controlled benchmark measurements, not claims about a public benchmark.
- Real deployments need sandboxing, authentication, rate limits, audit logging, and domain-specific policy checks.
