<!-- catalog
{
  "title": "Explain selectorless service backend ownership",
  "summary": "Identify the component responsible for creating or maintaining the backend records.",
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
  "use_when": "A Service has externally managed endpoints."
}
-->

# Explain selectorless service backend ownership

**Use when.** A Service has externally managed endpoints.

**Problem.** Readers expect pod labels to populate the endpoints automatically.

**Practice.** Identify the component responsible for creating or maintaining the backend records.

**Example (illustrative).** An external database service uses separately maintained EndpointSlices.

**Limits.** Use a disposable cluster/namespace and verify connectivity from the stated origin. Service existence, selected endpoints and external reachability are separate outcomes. The example is illustrative, not an executed result.

**Result to check.** Inspect the configured endpoints and their ownership.

**Evidence.** [Primary research lead](https://kubernetes.io/docs/concepts/services-networking/service/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
