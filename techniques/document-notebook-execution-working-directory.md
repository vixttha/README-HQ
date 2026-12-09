<!-- catalog
{
  "title": "Document notebook execution working directory",
  "summary": "Name the required execution directory and give a fixture path check.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "jupyter-reproduction",
    "research-expansion",
    "expansion-v015",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A notebook reads files using relative paths."
}
-->

# Document notebook execution working directory

**Use when.** A notebook reads files using relative paths.

**Problem.** Batch execution may resolve paths differently from an interactive session.

**Practice.** Name the required execution directory and give a fixture path check.

**Example (illustrative).** The notebook loads sample.csv from the documented data directory.

**Limits.** Use a fresh supported kernel, stated working directory and authorized fixtures. Saved outputs or widget state do not establish fresh execution, live interactivity or absence of cell errors. The example is illustrative, not an executed result.

**Result to check.** Run the documented batch invocation and confirm it locates the fixture.

**Evidence.** [Primary research lead](https://nbconvert.readthedocs.io/en/stable/execute_api.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
