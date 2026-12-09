<!-- catalog
{
  "title": "Mobile permission first use",
  "summary": "Complete a permission-dependent task and understand its denied-state fallback.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "mobile",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "document-permission-request-moment",
    "document-denied-or-revoked-permission-behavior",
    "first-success-milestone",
    "recovery-beside-the-failed-step"
  ]
}
-->

# Mobile permission first use

**Reader task.** Complete a permission-dependent task and understand its denied-state fallback.

**Use when.** A mobile project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Document the permission request moment](../techniques/document-permission-request-moment.md) | State which user action triggers the request, why it is needed, and what the OS dialog cannot explain by itself. |
| [Document denied or revoked permission behavior](../techniques/document-denied-or-revoked-permission-behavior.md) | Explain the actual fallback, unavailable action and supported settings route without promising unsupported functionality. |
| [Show a recognizable first result](../techniques/first-success-milestone.md) | Tell the reader what success looks like immediately after the first real task. |
| [Recovery beside the failed step](../techniques/recovery-beside-the-failed-step.md) | Put a common failure and its recovery close to the command or action that produces it. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Complete a permission-dependent task and understand its denied-state fallback. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
