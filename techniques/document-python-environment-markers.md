<!-- catalog
{
  "title": "Document Python environment markers",
  "summary": "Explain the actual marker conditions that affect installation and avoid treating every declared dependency as universal.",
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
  "use_when": "Package dependencies are conditional on interpreter or platform."
}
-->

# Document Python environment markers

**Use when.** Package dependencies are conditional on interpreter or platform.

**Problem.** Package dependencies are conditional on interpreter or platform. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Explain the actual marker conditions that affect installation and avoid treating every declared dependency as universal.

**Example (illustrative).** A dependency is selected only on a supported operating system.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Compare resolved dependencies for representative supported environments.

**Evidence.** [Primary research lead](https://packaging.python.org/en/latest/specifications/pyproject-toml/). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
