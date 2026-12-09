<!-- catalog
{
  "title": "Document module exclusion behavior",
  "summary": "State the affected version and the root configuration scope without implying a global ban.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "go-modules",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A project excludes specific dependency versions in its root module."
}
-->

# Document module exclusion behavior

**Use when.** A project excludes specific dependency versions in its root module.

**Problem.** A project excludes specific dependency versions in its root module. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** State the affected version and the root configuration scope without implying a global ban.

**Example (illustrative).** A root excludes a known incompatible dependency version.

**Limits.** Exclusion is not a universal security policy for all consumers. Do not change a production dependency graph for a test. The example is illustrative, not an executed result.

**Result to check.** Record the fixture's exclude directive and compare `go list -m all` before and after the intended exclusion in separate copies. Confirm the excluded version is absent and report the selected replacement version if any.

**Evidence.** [Official Go reference](https://go.dev/ref/mod#go-mod-file-exclude). Exclusions in the main module affect its selected graph, not downstream consumers globally. Live reference; target execution and README adoption remain unverified.
