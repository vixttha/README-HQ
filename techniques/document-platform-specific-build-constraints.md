<!-- catalog
{
  "title": "Document platform-specific build constraints",
  "summary": "Name the relevant platform or build tags and explain how they affect the actual source selection.",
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
  "use_when": "A Go package selects source files by build constraints."
}
-->

# Document platform-specific build constraints

**Use when.** A Go package selects source files by build constraints.

**Problem.** A Go package selects source files by build constraints. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name the relevant platform or build tags and explain how they affect the actual source selection.

**Example (illustrative).** A platform-specific implementation is selected for its supported target.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect the file selection for each documented target without claiming execution on untested hardware.

**Evidence.** [Primary research lead](https://go.dev/ref/mod). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
