<!-- catalog
{
  "title": "Explain package data inclusion",
  "summary": "Name the included resources and supported lookup route instead of assuming repository-relative paths survive installation.",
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
  "use_when": "Runtime behavior depends on non-code files shipped with a Python package."
}
-->

# Explain package data inclusion

**Use when.** Runtime behavior depends on non-code files shipped with a Python package.

**Problem.** Runtime behavior depends on non-code files shipped with a Python package. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name the included resources and supported lookup route instead of assuming repository-relative paths survive installation.

**Example (illustrative).** A shipped data fixture is accessed through the package resource mechanism.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Install the wheel outside the source tree and locate the fixture.

**Evidence.** [Primary research lead](https://packaging.python.org/en/latest/specifications/pyproject-toml/). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
