<!-- catalog
{
  "title": "Distinguish deterministic execution from cross-platform equivalence",
  "summary": "Describe the exact scope of reproducibility instead of promising identical values across all hardware and versions.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "ml-reproducibility",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A numerical run can be reproducible in one environment but differ across environments."
}
-->

# Distinguish deterministic execution from cross-platform equivalence

**Use when.** A numerical run can be reproducible in one environment but differ across environments.

**Problem.** A numerical run can be reproducible in one environment but differ across environments. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Describe the exact scope of reproducibility instead of promising identical values across all hardware and versions.

**Example (illustrative).** Repeated runs on one recorded environment agree under the defined rule.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Repeat on the stated environment and report cross-platform comparisons separately if performed.

**Evidence.** [Primary research lead](https://docs.pytorch.org/docs/stable/notes/randomness.html). Proposed documentation adaptation, not an independently executed target check.
