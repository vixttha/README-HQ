<!-- catalog
{
  "title": "Document storage class selection behavior",
  "summary": "Name the class expected by the example and whether default selection is intentional.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "kubernetes-storage",
    "research-expansion",
    "expansion-v014",
    "kubernetes",
    "k8s"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A manifest can request explicit or default storage classes."
}
-->

# Document storage class selection behavior

**Use when.** A manifest can request explicit or default storage classes.

**Problem.** Readers get different storage on different clusters.

**Practice.** Name the class expected by the example and whether default selection is intentional.

**Example (illustrative).** The example explicitly requests a fast test class.

**Limits.** Use a disposable namespace and test storage class. Claim binding, access modes and reclaim behavior depend on the provisioner and cluster; never test deletion against live data. The example is illustrative, not an executed result.

**Result to check.** Inspect the class selected for a new disposable claim.

**Evidence.** [Primary research lead](https://kubernetes.io/docs/concepts/storage/persistent-volumes/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
