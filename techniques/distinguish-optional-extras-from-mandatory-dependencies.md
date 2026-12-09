<!-- catalog
{
  "title": "Distinguish optional extras from mandatory dependencies",
  "summary": "Map actual extras to their declared dependency groups and explain which install expression requests each.",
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
  "use_when": "A Python package exposes named dependency extras."
}
-->

# Distinguish optional extras from mandatory dependencies

**Use when.** A Python package exposes named dependency extras.

**Problem.** A Python package exposes named dependency extras. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Map actual extras to their declared dependency groups and explain which install expression requests each.

**Example (illustrative).** A GUI extra installs its declared optional packages while the base remains usable.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect the base and extra dependency metadata and corresponding feature availability.

**Evidence.** [Primary research lead](https://packaging.python.org/en/latest/specifications/pyproject-toml/). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
