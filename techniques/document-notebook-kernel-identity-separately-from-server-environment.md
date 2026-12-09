<!-- catalog
{
  "title": "Document notebook kernel identity separately from server environment",
  "summary": "Name the kernel and give a simple runtime identity check inside the notebook.",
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
  "use_when": "A notebook server can launch several runtime kernels."
}
-->

# Document notebook kernel identity separately from server environment

**Use when.** A notebook server can launch several runtime kernels.

**Problem.** Readers install dependencies into the server environment instead of the selected kernel.

**Practice.** Name the kernel and give a simple runtime identity check inside the notebook.

**Example (illustrative).** The example selects the project kernel and prints its interpreter identity.

**Limits.** Use a fresh supported kernel, stated working directory and authorized fixtures. Saved outputs or widget state do not establish fresh execution, live interactivity or absence of cell errors. The example is illustrative, not an executed result.

**Result to check.** Run the notebook cell and compare its environment with the installation guide.

**Evidence.** [Primary research lead](https://nbconvert.readthedocs.io/en/stable/execute_api.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
