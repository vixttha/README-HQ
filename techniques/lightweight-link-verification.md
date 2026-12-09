<!-- catalog
{
  "title": "Lightweight link verification",
  "summary": "Check that critical relative targets and anchors resolve at the claimed revision.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "verification"
  ],
  "aliases": [
    "readme link checker"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Relative links, fragments, or evidence URLs can drift as files move."
}
-->

# Lightweight link verification

**Use when.** Relative links, fragments, or evidence URLs can drift as files move.

**Reader task.** Verification and trust.

**Problem.** Moved files and changed headings can break important navigation even when the Markdown source looks valid.

**Practice.** Check that critical relative targets and anchors resolve at the claimed revision.

**Example (illustrative).** Check local links and heading fragments on every documentation change.

**Limits.** Check the claimed revision and actual renderer; relative-path existence alone does not validate anchors, external access, or destination contents.

**Result to check.** A broken example link fails the check and the diagnostic names its source file and target.

**Evidence.** Illustrative practice. Add a project example or test result when this technique is evaluated.
