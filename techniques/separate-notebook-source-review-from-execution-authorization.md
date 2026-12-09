<!-- catalog
{
  "title": "Separate notebook source review from execution authorization",
  "summary": "Tell users how to inspect cells and dependencies before running them in the intended environment.",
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
  "use_when": "A notebook contains executable cells supplied by another party."
}
-->

# Separate notebook source review from execution authorization

**Use when.** A notebook contains executable cells supplied by another party.

**Problem.** Readers treat a viewable notebook as approved code to execute.

**Practice.** Tell users how to inspect cells and dependencies before running them in the intended environment.

**Example (illustrative).** A reviewer inspects file access and dependencies before executing a sample notebook.

**Limits.** Review unfamiliar notebook source and dependencies before executing it. A trusted output or static preview is not authorization to run arbitrary code; use an isolated environment. The example is illustrative, not an executed result.

**Result to check.** Confirm the review route can be followed without running cells.

**Evidence.** [Primary research lead](https://github.com/jupyter/notebook/blob/main/docs/source/notebook.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
