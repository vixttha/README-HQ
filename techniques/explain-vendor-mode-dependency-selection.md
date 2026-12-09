<!-- catalog
{
  "title": "Explain vendor-mode dependency selection",
  "summary": "State when the build reads vendored dependencies and the supported refresh route.",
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
  "use_when": "A Go repository maintains a vendor directory."
}
-->

# Explain vendor-mode dependency selection

**Use when.** A Go repository maintains a vendor directory.

**Problem.** A Go repository maintains a vendor directory. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** State when the build reads vendored dependencies and the supported refresh route.

**Example (illustrative).** A pinned offline build uses the committed vendor inventory.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Build a disposable checkout in the documented vendor mode without assuming network access.

**Evidence.** [Primary research lead](https://go.dev/ref/mod). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
