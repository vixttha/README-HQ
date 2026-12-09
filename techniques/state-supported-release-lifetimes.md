<!-- catalog
{
  "title": "State supported release lifetimes",
  "summary": "Show which release series receive fixes and when support ends.",
  "tasks": [
    "overview"
  ],
  "tags": [
    "maintenance"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Multiple released versions have different support windows."
}
-->

# State supported release lifetimes

**Use when.** Multiple released versions have different support windows.

**Problem.** Multiple released versions have different support windows. Missing documentation makes the reader's interpretation or next action ambiguous.

**Practice.** Link a maintained support matrix and distinguish security fixes from feature maintenance and end of support.

**Example (illustrative).** Illustrative: series 2 receives fixes through a stated date; series 1 is unsupported.

**Limits.** Apply only where the stated condition holds. Do not claim evidence for untested environments, inaccessible inputs or unsupported variants.

**Result to check.** A reader can determine whether their installed series still receives fixes.

**Evidence.** Research leads, not a verified reader outcome: [Kubernetes releases](https://kubernetes.io/releases/)
