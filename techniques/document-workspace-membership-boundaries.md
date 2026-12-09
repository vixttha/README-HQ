<!-- catalog
{
  "title": "Document workspace membership boundaries",
  "summary": "Identify the modules included by the workspace and distinguish workspace development from individual module consumption.",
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
  "use_when": "A Go workspace spans several modules."
}
-->

# Document workspace membership boundaries

**Use when.** A Go workspace spans several modules.

**Problem.** A Go workspace spans several modules. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Identify the modules included by the workspace and distinguish workspace development from individual module consumption.

**Example (illustrative).** A sibling service is included only in the development workspace.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Compare a workspace build with an individual module build.

**Evidence.** [Primary research lead](https://go.dev/ref/mod). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
