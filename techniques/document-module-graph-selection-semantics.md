<!-- catalog
{
  "title": "Document module graph selection semantics",
  "summary": "Explain how to inspect selected versions and distinguish declared minimum requirements from chosen dependencies.",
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
  "use_when": "A dependency version list is not identical to the selected build graph."
}
-->

# Document module graph selection semantics

**Use when.** A dependency version list is not identical to the selected build graph.

**Problem.** A dependency version list is not identical to the selected build graph. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Explain how to inspect selected versions and distinguish declared minimum requirements from chosen dependencies.

**Example (illustrative).** A dependency requested at different versions is resolved to the documented selected version.

**Limits.** Account for graph pruning, replacements and workspace mode. Do not treat every version in the graph as an installed selected version. The example is illustrative, not an executed result.

**Result to check.** Capture `go mod graph` and `go list -m all` from a fixture with converging version requirements. Identify the actual selected version and explain why it differs from a lower direct requirement.

**Evidence.** [Official Go reference](https://go.dev/ref/mod#minimal-version-selection). Minimum requirements feed module selection; the selected build list can differ from direct declarations. Live reference; target execution and README adoption remain unverified.
