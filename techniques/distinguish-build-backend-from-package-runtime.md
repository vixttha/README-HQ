<!-- catalog
{
  "title": "Distinguish build backend from package runtime",
  "summary": "Name the actual backend and build requirements separately from what consumers need to run the package.",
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
  "use_when": "A Python project declares a build system separately from runtime dependencies."
}
-->

# Distinguish build backend from package runtime

**Use when.** A Python project declares a build system separately from runtime dependencies.

**Problem.** A Python project declares a build system separately from runtime dependencies. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name the actual backend and build requirements separately from what consumers need to run the package.

**Example (illustrative).** A wheel is built by a declared backend while the installed package has different runtime requirements.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Build the package and inspect its runtime metadata independently.

**Evidence.** [Primary research lead](https://packaging.python.org/en/latest/specifications/pyproject-toml/). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
