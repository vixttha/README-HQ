<!-- catalog
{
  "title": "Cleanup or reset instructions",
  "summary": "Show how a reader can leave a temporary demo or restore a clean starting point.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "maintenance"
  ],
  "aliases": [
    "reset demo state"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A trial or setup leaves state readers may need to reset."
}
-->

# Cleanup or reset instructions

**Use when.** A trial or setup leaves state readers may need to reset.

**Reader task.** Quickstart and adoption.

**Problem.** A trial can leave files, processes or configuration behind, making the next run start from an unexpected state.

**Practice.** Show how a reader can leave a temporary demo or restore a clean starting point.

**Example (illustrative).** Stop the demo, remove its generated output directory, and rerun from the starter fixture.

**Limits.** Separate disposable trial state from existing user data. Describe reversible cleanup first; require explicit confirmation before destructive actions.

**Result to check.** A repeat run matches the expected starting state and the listed retained files are still present.

**Evidence.** Illustrative practice. Add a project example or test result when this technique is evaluated.
