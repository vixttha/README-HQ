<!-- catalog
{
  "title": "Mobile permission denial recovery",
  "summary": "Recover or identify the unavailable feature after permission denial.",
  "tasks": [
    "first-result"
  ],
  "tags": [
    "mobile",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "document-denied-or-revoked-permission-behavior",
    "diagnostic-decision-guide",
    "known-limitations-and-workarounds",
    "task-local-help-link"
  ]
}
-->

# Mobile permission denial recovery

**Reader task.** Recover or identify the unavailable feature after permission denial.

**Use when.** A mobile project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Document denied or revoked permission behavior](../techniques/document-denied-or-revoked-permission-behavior.md) | Explain the actual fallback, unavailable action and supported settings route without promising unsupported functionality. |
| [Diagnostic decision guide](../techniques/diagnostic-decision-guide.md) | Route different symptoms to the relevant fix instead of listing generic troubleshooting. |
| [Known limitations and workarounds](../techniques/known-limitations-and-workarounds.md) | State a known constraint and the currently supported path around it. |
| [Task-local help link](../techniques/task-local-help-link.md) | Put the relevant support path beside a high-friction step. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Recover or identify the unavailable feature after permission denial. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
