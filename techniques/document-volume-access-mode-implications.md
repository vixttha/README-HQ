<!-- catalog
{
  "title": "Document volume access mode implications",
  "summary": "Name the access mode and the supported workload placement pattern.",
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
  "use_when": "A workload requests persistent storage with a declared access mode."
}
-->

# Document volume access mode implications

**Use when.** A workload requests persistent storage with a declared access mode.

**Problem.** Readers infer multi-node writer support from an arbitrary storage class.

**Practice.** Name the access mode and the supported workload placement pattern.

**Example (illustrative).** A single-writer deployment documents how its storage is attached.

**Limits.** Use a disposable namespace and test storage class. Claim binding, access modes and reclaim behavior depend on the provisioner and cluster; never test deletion against live data. The example is illustrative, not an executed result.

**Result to check.** Inspect the bound claim and verify the supported placement.

**Evidence.** [Primary research lead](https://kubernetes.io/docs/concepts/storage/persistent-volumes/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
