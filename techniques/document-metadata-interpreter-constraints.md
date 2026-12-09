<!-- catalog
{
  "title": "Document metadata interpreter constraints",
  "summary": "State the declared interpreter constraint separately from the narrower tested runtime matrix.",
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
  "use_when": "A package declares supported Python versions in metadata."
}
-->

# Document metadata interpreter constraints

**Use when.** A package declares supported Python versions in metadata.

**Problem.** A package declares supported Python versions in metadata. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** State the declared interpreter constraint separately from the narrower tested runtime matrix.

**Example (illustrative).** Metadata permits a version range while CI covers named versions.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Compare package metadata with the supported and tested version statement.

**Evidence.** [Primary research lead](https://packaging.python.org/en/latest/specifications/pyproject-toml/). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
