<!-- catalog
{
  "title": "Explain dependency feature forwarding",
  "summary": "Identify the wrapper feature and which dependency feature it enables.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "rust-packaging",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A wrapper crate forwards selected features to a dependency."
}
-->

# Explain dependency feature forwarding

**Use when.** A wrapper crate forwards selected features to a dependency.

**Problem.** A wrapper crate forwards selected features to a dependency. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Identify the wrapper feature and which dependency feature it enables.

**Example (illustrative).** A wrapper's TLS mode enables the corresponding dependency integration.

**Limits.** Forwarding syntax and optional dependency activation have different effects. Check whether the dependency is actually present and enabled. The example is illustrative, not an executed result.

**Result to check.** Inspect the wrapper feature declaration and dependency feature graph with and without the wrapper feature enabled. Test the documented consumer capability in the intended configuration.

**Evidence.** [Cargo Book — features](https://doc.rust-lang.org/cargo/reference/features.html#dependency-features). A package feature may request a feature on a dependency, including conditional forwarding where supported. Live reference; target execution and README adoption remain unverified.
