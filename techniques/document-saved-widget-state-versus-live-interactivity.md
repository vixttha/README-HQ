<!-- catalog
{
  "title": "Document saved widget state versus live interactivity",
  "summary": "Label the capabilities of the saved display and the live route.",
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
  "use_when": "A notebook stores interactive widget output."
}
-->

# Document saved widget state versus live interactivity

**Use when.** A notebook stores interactive widget output.

**Problem.** Readers assume a static export offers the same behavior as a running kernel.

**Practice.** Label the capabilities of the saved display and the live route.

**Example (illustrative).** A static plot preview is available while a live kernel supports recomputation.

**Limits.** Use a fresh supported kernel, stated working directory and authorized fixtures. Saved outputs or widget state do not establish fresh execution, live interactivity or absence of cell errors. The example is illustrative, not an executed result.

**Result to check.** Open the exported view and the running notebook and compare available interactions.

**Evidence.** [Primary research lead](https://nbconvert.readthedocs.io/en/stable/execute_api.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
