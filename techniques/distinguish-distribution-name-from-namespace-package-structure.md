<!-- catalog
{
  "title": "Distinguish distribution name from namespace package structure",
  "summary": "Explain which distribution provides each importable portion and which namespace is shared.",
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
  "use_when": "A project uses a shared or namespace import layout."
}
-->

# Distinguish distribution name from namespace package structure

**Use when.** A project uses a shared or namespace import layout.

**Problem.** A project uses a shared or namespace import layout. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Explain which distribution provides each importable portion and which namespace is shared.

**Example (illustrative).** Two separately installed distributions contribute different subpackages under one namespace.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect import locations in an isolated environment.

**Evidence.** [Primary research lead](https://packaging.python.org/en/latest/specifications/pyproject-toml/). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
