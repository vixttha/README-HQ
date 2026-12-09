<!-- catalog
{
  "title": "Explain module replacement scope",
  "summary": "Distinguish local replacement from dependency metadata used by consumers.",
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
  "use_when": "A Go workspace uses replace directives for development."
}
-->

# Explain module replacement scope

**Use when.** A Go workspace uses replace directives for development.

**Problem.** A Go workspace uses replace directives for development. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Distinguish local replacement from dependency metadata used by consumers.

**Example (illustrative).** A development root replaces a dependency with a sibling directory; external consumers do not inherit that root choice.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Build the documented development checkout and inspect a clean consumer separately.

**Evidence.** [Primary research lead](https://go.dev/ref/mod). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
