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

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect the selected module graph for the documented root.

**Evidence.** [Primary research lead](https://go.dev/ref/mod). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
