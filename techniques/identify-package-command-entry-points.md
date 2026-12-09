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

**Limits.** Executable names may collide with other installed distributions. Do not assume identical command launch behavior across console and GUI entry points. The example is illustrative, not an executed result.

**Result to check.** Inspect the wheel's entry_points.txt, install in a clean fixture environment, and invoke the installed command using the environment's executable path. Verify its documented harmless output without relying on the source working directory.

**Evidence.** [Official Python packaging reference](https://packaging.python.org/en/latest/specifications/pyproject-toml/#entry-points). Console and GUI scripts are metadata-defined entry points, distinct from source-only scripts. Live reference; target execution and README adoption remain unverified.
