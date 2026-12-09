<!-- catalog
{
  "title": "Identify package command entry points",
  "summary": "Name the installed command and its declared entry point; distinguish it from a source-only script.",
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
  "use_when": "A distribution creates console or GUI entry points."
}
-->

# Identify package command entry points

**Use when.** A distribution creates console or GUI entry points.

**Problem.** A distribution creates console or GUI entry points. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name the installed command and its declared entry point; distinguish it from a source-only script.

**Example (illustrative).** An installed console command routes to the declared package callable.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Install the built fixture and invoke the actual entry point.

**Evidence.** [Primary research lead](https://packaging.python.org/en/latest/specifications/pyproject-toml/). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
