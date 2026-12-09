<!-- catalog
{
  "title": "Document notebook output trust boundary",
  "summary": "Explain the trust distinction and provide a review-first path rather than blanket trust instructions.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "jupyter-trust",
    "research-expansion",
    "expansion-v015",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A notebook includes previously saved rich output."
}
-->

# Document notebook output trust boundary

**Use when.** A notebook includes previously saved rich output.

**Problem.** Readers assume opening the file implies its active content is trusted.

**Practice.** Explain the trust distinction and provide a review-first path rather than blanket trust instructions.

**Example (illustrative).** An unfamiliar notebook is reviewed before any active content is enabled.

**Limits.** Review unfamiliar notebook source and dependencies before executing it. A trusted output or static preview is not authorization to run arbitrary code; use an isolated environment. The example is illustrative, not an executed result.

**Result to check.** Open a harmless unsigned fixture and inspect the trust indicator.

**Evidence.** [Primary research lead](https://github.com/jupyter/notebook/blob/main/docs/source/notebook.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
