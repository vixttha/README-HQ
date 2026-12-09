<!-- catalog
{
  "title": "Document package metadata project URLs",
  "summary": "Map metadata labels to their intended destination and confirm consistency with the README routes.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "python-packaging",
    "research-expansion",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A package registry exposes links derived from metadata."
}
-->

# Document package metadata project URLs

**Use when.** A package registry exposes links derived from metadata.

**Problem.** A package registry exposes links derived from metadata. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Map metadata labels to their intended destination and confirm consistency with the README routes.

**Example (illustrative).** Documentation and issue tracker URLs lead to different actual destinations.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect the built metadata and rendered listing.

**Evidence.** [Primary research lead](https://packaging.python.org/en/latest/specifications/pyproject-toml/). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
