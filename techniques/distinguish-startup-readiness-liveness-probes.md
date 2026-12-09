<!-- catalog
{
  "title": "Distinguish startup readiness and liveness probes",
  "summary": "Explain which probe allows traffic, which protects initialization and which may trigger restart.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "kubernetes"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A deployed service has several health signals with different consequences."
}
-->

# Distinguish startup readiness and liveness probes

**Use when.** A deployed service has several health signals with different consequences.

**Problem.** A deployed service has several health signals with different consequences. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Explain which probe allows traffic, which protects initialization and which may trigger restart.

**Example (illustrative).** A startup probe delays other probes while readiness indicates traffic eligibility.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Inspect declared probe configuration and observe the corresponding test workload state.

**Evidence.** Primary guidance: [probe documentation](https://kubernetes.io/docs/concepts/workloads/pods/probes/). This is a proposed README adaptation, not an independently observed reader outcome.
