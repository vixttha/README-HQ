<!-- catalog
{
  "title": "Distinguish module cache from vendored sources",
  "summary": "Describe the actual dependency source and explain which local state is disposable.",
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
  "use_when": "A Go build can use local cached or vendored dependencies."
}
-->

# Distinguish module cache from vendored sources

**Use when.** A Go build can use local cached or vendored dependencies.

**Problem.** A Go build can use local cached or vendored dependencies. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Describe the actual dependency source and explain which local state is disposable.

**Example (illustrative).** A module cache is not the same artifact as a committed vendor tree.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect the selected build mode and source inventory.

**Evidence.** [Primary research lead](https://go.dev/ref/mod). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
