<!-- catalog
{
  "title": "Document major-version import paths",
  "summary": "Show the actual module and import paths for the selected major version, not just its tag.",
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
  "use_when": "A Go module has multiple semantic major releases."
}
-->

# Document major-version import paths

**Use when.** A Go module has multiple semantic major releases.

**Problem.** A Go module has multiple semantic major releases. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Show the actual module and import paths for the selected major version, not just its tag.

**Example (illustrative).** A version-two module uses its declared major-version import path.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Compile a fixture importing the documented path at the selected version.

**Evidence.** [Primary research lead](https://go.dev/ref/mod). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
