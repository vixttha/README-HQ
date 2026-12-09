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

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Compare the module graph with the recorded version output.

**Evidence.** [Primary research lead](https://go.dev/ref/mod). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
