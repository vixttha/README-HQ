<!-- catalog
{
  "title": "Combined-commit proof",
  "summary": "Tie a merge-readiness claim to tests on the exact combined content.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "verification",
    "release-evidence"
  ],
  "aliases": [
    "integrated commit validation"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Changes were tested individually and also need integration evidence."
}
-->

# Combined-commit proof

**Use when.** Changes were tested individually and also need integration evidence.

**Reader task.** Verification and trust.

**Problem.** Individually passing changes can fail when combined, so a prior branch result may not substantiate the merge candidate.

**Practice.** Tie a merge-readiness claim to tests on the exact combined content.

**Example (illustrative).** Report tests run on the candidate containing both changes and the target branch revision.

**Limits.** Tie the result to the exact tested combined tree and distinguish it from individual-branch results. Do not treat a clean merge or conflict-free preview as passing integration tests.

**Result to check.** The receipt identifies the exact combined commit and covers the stated integration path.

**Evidence.** Illustrative practice. Add a project example or test result when this technique is evaluated.
