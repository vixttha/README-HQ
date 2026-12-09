<!-- catalog
{
  "title": "Kubernetes maintenance availability",
  "summary": "Prepare maintenance without claiming unsupported uptime guarantees.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "kubernetes",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "document-disruption-budget-scope",
    "separate-stateful-and-replaceable-resource-lifecycles",
    "give-readers-an-upgrade-preflight",
    "known-limitations-and-workarounds"
  ]
}
-->

# Kubernetes maintenance availability

**Reader task.** Prepare maintenance without claiming unsupported uptime guarantees.

**Use when.** A kubernetes project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Document disruption budget scope](../techniques/document-disruption-budget-scope.md) | Name the selected workload, tolerated disruption and scenarios not covered by the budget. |
| [Separate stateful and replaceable resource lifecycles](../techniques/separate-stateful-and-replaceable-resource-lifecycles.md) | Explain which components can be replaced independently and where destructive replacement has persistent consequences. |
| [Give readers an upgrade preflight](../techniques/give-readers-an-upgrade-preflight.md) | Link a compatibility check readers can run before an upgrade changes their existing installation. |
| [Known limitations and workarounds](../techniques/known-limitations-and-workarounds.md) | State a known constraint and the currently supported path around it. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Prepare maintenance without claiming unsupported uptime guarantees. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
