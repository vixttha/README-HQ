<!-- catalog
{
  "title": "Document service selector to workload relationship",
  "summary": "Show the relevant selector and matching workload labels.",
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
  "use_when": "A service selects backends using labels."
}
-->

# Document service selector to workload relationship

**Use when.** A service selects backends using labels.

**Problem.** A valid Service object may have no matching endpoints.

**Practice.** Show the relevant selector and matching workload labels.

**Example (illustrative).** The web service selects pods labeled app=web.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare selectors with the actual pod labels and endpoints.

**Evidence.** [Primary research lead](https://kubernetes.io/docs/concepts/services-networking/service/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
