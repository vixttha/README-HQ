<!-- catalog
{
  "title": "Document notebook execution failure policy",
  "summary": "State whether execution stops on errors and how intentionally failing cells are identified.",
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
  "use_when": "A batch runner can handle cell errors in different ways."
}
-->

# Document notebook execution failure policy

**Use when.** A batch runner can handle cell errors in different ways.

**Problem.** A saved output file may be mistaken for a completely successful execution.

**Practice.** State whether execution stops on errors and how intentionally failing cells are identified.

**Example (illustrative).** The reproduction notebook treats unexpected cell errors as a failed run.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Execute a test copy with a harmless deliberate error and inspect the outcome.

**Evidence.** [Primary research lead](https://nbconvert.readthedocs.io/en/stable/execute_api.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
