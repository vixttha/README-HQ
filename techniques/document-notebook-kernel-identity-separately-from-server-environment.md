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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Run the notebook cell and compare its environment with the installation guide.

**Evidence.** [Primary research lead](https://nbconvert.readthedocs.io/en/stable/execute_api.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
