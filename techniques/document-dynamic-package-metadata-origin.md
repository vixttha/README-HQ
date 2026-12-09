<!-- catalog
{
  "title": "Document dynamic package metadata origin",
  "summary": "Identify dynamic fields and their authoritative inputs rather than presenting duplicated static values as canonical.",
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
  "use_when": "A package derives version or other metadata at build time."
}
-->

# Document dynamic package metadata origin

**Use when.** A package derives version or other metadata at build time.

**Problem.** A package derives version or other metadata at build time. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Identify dynamic fields and their authoritative inputs rather than presenting duplicated static values as canonical.

**Example (illustrative).** A version generated from a release tag is distinguished from the source filename.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Build a fixture and compare generated metadata with its authoritative input.

**Evidence.** [Primary research lead](https://packaging.python.org/en/latest/specifications/pyproject-toml/). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
