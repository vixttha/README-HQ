<!-- catalog
{
  "title": "Document storage reclaim policy before teardown",
  "summary": "State the reclaim behavior for the actual storage class before giving cleanup steps.",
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
  "use_when": "A Kubernetes example creates persistent volumes."
}
-->

# Document storage reclaim policy before teardown

**Use when.** A Kubernetes example creates persistent volumes.

**Problem.** Deleting a claim may delete data unexpectedly.

**Practice.** State the reclaim behavior for the actual storage class before giving cleanup steps.

**Example (illustrative).** A disposable test class deletes its backing volume when reclaimed.

**Limits.** Use a disposable namespace and test storage class. Claim binding, access modes and reclaim behavior depend on the provisioner and cluster; never test deletion against live data. The example is illustrative, not an executed result.

**Result to check.** Inspect the provisioned policy and exercise cleanup only in a disposable environment.

**Evidence.** [Primary research lead](https://kubernetes.io/docs/concepts/storage/persistent-volumes/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
