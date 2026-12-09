<!-- catalog
{
  "title": "Separate feature availability from runtime activation",
  "summary": "Describe compile-time inclusion and the separate runtime condition for using the feature.",
  "tasks": [
    "handoff",
    "quickstart"
  ],
  "tags": [
    "rust-packaging",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A build includes optional code that still requires runtime configuration."
}
-->

# Separate feature availability from runtime activation

**Use when.** A build includes optional code that still requires runtime configuration.

**Problem.** A build includes optional code that still requires runtime configuration. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Describe compile-time inclusion and the separate runtime condition for using the feature.

**Example (illustrative).** A build includes an adapter but it activates only when configured.

**Limits.** Feature availability does not establish credentials, service readiness or successful runtime activation. The example is illustrative, not an executed result.

**Result to check.** Build two fixture configurations with and without the feature. In the enabled configuration, test the actual runtime activation condition and a harmless disabled-state behavior; report build presence and runtime state independently.

**Evidence.** [Cargo Book — features](https://doc.rust-lang.org/cargo/reference/features.html#the-features-section). Compile-time feature selection determines included code, not whether a configured runtime service is active. Live reference; target execution and README adoption remain unverified.
