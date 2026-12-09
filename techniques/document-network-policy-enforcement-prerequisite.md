<!-- catalog
{
  "title": "Document network policy enforcement prerequisite",
  "summary": "Name the supported enforcing network plugin or environment and a negative connectivity test.",
  "tasks": [
    "verification",
    "quickstart"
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
  "use_when": "A cluster example relies on Kubernetes NetworkPolicy."
}
-->

# Document network policy enforcement prerequisite

**Use when.** A cluster example relies on Kubernetes NetworkPolicy.

**Problem.** A manifest may be accepted without actual enforcement by the network implementation.

**Practice.** Name the supported enforcing network plugin or environment and a negative connectivity test.

**Example (illustrative).** A test client outside the allowed group cannot reach the protected service.

**Limits.** Use a disposable cluster or namespace with a network plugin that enforces the policy. Manifest acceptance is not proof of effective isolation; test both allowed and denied paths. The example is illustrative, not an executed result.

**Result to check.** Run both permitted and denied connections in a disposable cluster.

**Evidence.** [Primary research lead](https://kubernetes.io/docs/concepts/services-networking/network-policies/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
