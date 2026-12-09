<!-- catalog
{
  "title": "Kubernetes deployment evidence",
  "summary": "Tie health and availability claims to a named workload revision.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "kubernetes",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "distinguish-startup-readiness-liveness-probes",
    "document-disruption-budget-scope",
    "exact-revision-walkthrough",
    "claim-scope-labels"
  ]
}
-->

# Kubernetes deployment evidence

**Reader task.** Tie health and availability claims to a named workload revision.

**Use when.** A kubernetes project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Distinguish startup readiness and liveness probes](../techniques/distinguish-startup-readiness-liveness-probes.md) | Explain which probe allows traffic, which protects initialization and which may trigger restart. |
| [Document disruption budget scope](../techniques/document-disruption-budget-scope.md) | Name the selected workload, tolerated disruption and scenarios not covered by the budget. |
| [Execute the documented walkthrough](../techniques/exact-revision-walkthrough.md) | Replay the reader’s published steps at the named revision and verify the result. |
| [Label the scope of compatibility evidence](../techniques/claim-scope-labels.md) | State the version, platform, capability, and checks that support a compatibility claim. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Tie health and availability claims to a named workload revision. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
