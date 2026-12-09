<!-- catalog
{
  "title": "Kubernetes probe triage",
  "summary": "Interpret a failed probe and locate the relevant troubleshooting path.",
  "tasks": [
    "first-result"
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
    "diagnostic-decision-guide",
    "expected-output-contract",
    "recovery-beside-the-failed-step"
  ]
}
-->

# Kubernetes probe triage

**Reader task.** Interpret a failed probe and locate the relevant troubleshooting path.

**Use when.** A kubernetes project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Distinguish startup readiness and liveness probes](../techniques/distinguish-startup-readiness-liveness-probes.md) | Explain which probe allows traffic, which protects initialization and which may trigger restart. |
| [Diagnostic decision guide](../techniques/diagnostic-decision-guide.md) | Route different symptoms to the relevant fix instead of listing generic troubleshooting. |
| [Expected output contract](../techniques/expected-output-contract.md) | Separate stable result fields from variable example values when exact comparison matters. |
| [Recovery beside the failed step](../techniques/recovery-beside-the-failed-step.md) | Put a common failure and its recovery close to the command or action that produces it. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Interpret a failed probe and locate the relevant troubleshooting path. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
