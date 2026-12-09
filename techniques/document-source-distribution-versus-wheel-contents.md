<!-- catalog
{
  "title": "Document source distribution versus wheel contents",
  "summary": "Describe what a source archive contains and what the installed wheel actually includes.",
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
  "use_when": "A package publishes different build artifact types."
}
-->

# Document source distribution versus wheel contents

**Use when.** A package publishes different build artifact types.

**Problem.** A package publishes different build artifact types. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Describe what a source archive contains and what the installed wheel actually includes.

**Example (illustrative).** A source archive includes build inputs not installed with the runtime wheel.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect both artifact inventories from the same revision.

**Evidence.** [Primary research lead](https://packaging.python.org/en/latest/specifications/pyproject-toml/). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
