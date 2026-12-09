<!-- catalog
{
  "title": "Distinguish ingress and egress isolation",
  "summary": "State which traffic direction is isolated and the required peer rules.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "kubernetes-policy",
    "research-expansion",
    "expansion-v014",
    "kubernetes",
    "k8s"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A workload is selected by one or more network policies."
}
-->

# Distinguish ingress and egress isolation

**Use when.** A workload is selected by one or more network policies.

**Problem.** Readers interpret an inbound rule as controlling outbound traffic too.

**Practice.** State which traffic direction is isolated and the required peer rules.

**Example (illustrative).** The database restricts ingress while the client has a separate egress policy.

**Limits.** Use a disposable cluster or namespace with a network plugin that enforces the policy. Manifest acceptance is not proof of effective isolation; test both allowed and denied paths. The example is illustrative, not an executed result.

**Result to check.** Test the documented direction independently.

**Evidence.** [Primary research lead](https://kubernetes.io/docs/concepts/services-networking/network-policies/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
