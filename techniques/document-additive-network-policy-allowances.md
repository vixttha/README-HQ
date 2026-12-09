<!-- catalog
{
  "title": "Document additive network policy allowances",
  "summary": "Show the combined permitted connections rather than a last-rule-wins order.",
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
  "use_when": "A workload matches several network policies."
}
-->

# Document additive network policy allowances

**Use when.** A workload matches several network policies.

**Problem.** Readers assume a later policy overrides an earlier rule.

**Practice.** Show the combined permitted connections rather than a last-rule-wins order.

**Example (illustrative).** Two policies allow distinct client groups to reach one service.

**Limits.** Use a disposable cluster or namespace with a network plugin that enforces the policy. Manifest acceptance is not proof of effective isolation; test both allowed and denied paths. The example is illustrative, not an executed result.

**Result to check.** Compare effective connectivity for both allowed groups and an excluded group.

**Evidence.** [Primary research lead](https://kubernetes.io/docs/concepts/services-networking/network-policies/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
