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

**Problem.** A reader may mistake a failed readiness check for a restart trigger or assume an initialization check means the service can already receive traffic.

**Practice.** Explain which probe allows traffic, which protects initialization and which may trigger restart.

**Example (illustrative).** A startup probe delays other probes while readiness indicates traffic eligibility.

**Limits.** Use an isolated fixture and the actual probe thresholds, restart policy and service configuration. Do not induce outages in production or infer external availability from Pod readiness alone. The example is illustrative, not an executed result.

**Result to check.** Inspect the actual startupProbe, readinessProbe and livenessProbe configuration in a disposable Kubernetes fixture. Observe delayed startup, a controlled readiness failure and an independently configured liveness failure; record Pod readiness, endpoint eligibility and container restart count separately.

**Evidence.** [Kubernetes probe guidance](https://kubernetes.io/docs/concepts/workloads/pods/probes/). Startup success enables the other configured probes; repeated startup/liveness failure can cause a restart, while readiness failure makes the Pod unready without itself restarting the container. Live source inspected; target execution and README adoption remain unverified.

**Related technique.** [give a readiness check before the first request](give-a-readiness-check-before-the-first-request.md). The generic readiness check tells the reader when a dependency can accept requests. This Kubernetes-specific record distinguishes startup gating, traffic eligibility and restart consequences.
