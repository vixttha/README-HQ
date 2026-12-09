<!-- catalog
{
  "title": "Document service exposure type and reachability",
  "summary": "Name the exposure type and give the expected connection origin.",
  "tasks": [
    "first-result"
  ],
  "tags": [
    "kubernetes-services",
    "research-expansion",
    "expansion-v014",
    "kubernetes",
    "k8s"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A Kubernetes workload is accessed through a Service."
}
-->

# Document service exposure type and reachability

**Use when.** A Kubernetes workload is accessed through a Service.

**Problem.** Readers assume internal services are publicly reachable.

**Practice.** Name the exposure type and give the expected connection origin.

**Example (illustrative).** A ClusterIP endpoint is tested from inside the cluster.

**Limits.** Use a disposable cluster/namespace and verify connectivity from the stated origin. Service existence, selected endpoints and external reachability are separate outcomes. The example is illustrative, not an executed result.

**Result to check.** Connect from the supported origin and inspect the Service type.

**Evidence.** [Primary research lead](https://kubernetes.io/docs/concepts/services-networking/service/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
