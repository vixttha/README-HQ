<!-- catalog
{
  "title": "Document disruption budget scope",
  "summary": "Name the selected workload, tolerated disruption and scenarios not covered by the budget.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "kubernetes"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A workload relies on availability controls during maintenance."
}
-->

# Document disruption budget scope

**Use when.** A workload relies on availability controls during maintenance.

**Problem.** A workload relies on availability controls during maintenance. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Name the selected workload, tolerated disruption and scenarios not covered by the budget.

**Example (illustrative).** A budget constrains supported voluntary evictions but is not a promise against all outages.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Compare budget selectors and supported maintenance scenarios in a nonproduction cluster.

**Evidence.** Primary guidance: [pdb documentation](https://kubernetes.io/docs/concepts/workloads/pods/disruptions/). This is a proposed README adaptation, not an independently observed reader outcome.
