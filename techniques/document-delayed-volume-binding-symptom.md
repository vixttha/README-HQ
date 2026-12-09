<!-- catalog
{
  "title": "Document delayed volume binding symptom",
  "summary": "Explain the dependency on scheduling and the expected transition after a consumer exists.",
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
  "use_when": "A storage class delays provisioning until workload placement."
}
-->

# Document delayed volume binding symptom

**Use when.** A storage class delays provisioning until workload placement.

**Problem.** A pending claim is mistaken for an immediate storage failure.

**Practice.** Explain the dependency on scheduling and the expected transition after a consumer exists.

**Example (illustrative).** A claim remains pending until the test workload can be scheduled.

**Limits.** Use a disposable namespace and test storage class. Claim binding, access modes and reclaim behavior depend on the provisioner and cluster; never test deletion against live data. The example is illustrative, not an executed result.

**Result to check.** Inspect claim and pod events together.

**Evidence.** [Primary research lead](https://kubernetes.io/docs/concepts/storage/persistent-volumes/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
