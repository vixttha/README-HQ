<!-- catalog
{
  "title": "Distinguish claim identity from bound storage identity",
  "summary": "Show how the namespaced claim maps to the bound volume and its storage provider.",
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
  "use_when": "A workload mounts storage through a persistent volume claim."
}
-->

# Distinguish claim identity from bound storage identity

**Use when.** A workload mounts storage through a persistent volume claim.

**Problem.** A reader investigates the wrong resource during recovery.

**Practice.** Show how the namespaced claim maps to the bound volume and its storage provider.

**Example (illustrative).** The app-data claim points to a separately named volume.

**Limits.** Use a disposable namespace and test storage class. Claim binding, access modes and reclaim behavior depend on the provisioner and cluster; never test deletion against live data. The example is illustrative, not an executed result.

**Result to check.** Read the claim binding and match it to the backing resource.

**Evidence.** [Primary research lead](https://kubernetes.io/docs/concepts/storage/persistent-volumes/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
