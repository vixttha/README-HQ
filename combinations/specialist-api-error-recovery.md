<!-- catalog
{
  "title": "API error recovery",
  "summary": "Recognize a documented API failure and find the correct recovery action.",
  "tasks": [
    "first-result"
  ],
  "tags": [
    "api",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "document-structured-api-error-responses",
    "expected-output-contract",
    "recovery-beside-the-failed-step",
    "task-local-help-link"
  ]
}
-->

# API error recovery

**Reader task.** Recognize a documented API failure and find the correct recovery action.

**Use when.** A api project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Document structured API error responses](../techniques/document-structured-api-error-responses.md) | List stable error fields, machine-readable codes, status, and the client's next action for representative failures. |
| [Expected output contract](../techniques/expected-output-contract.md) | Separate stable result fields from variable example values when exact comparison matters. |
| [Recovery beside the failed step](../techniques/recovery-beside-the-failed-step.md) | Put a common failure and its recovery close to the command or action that produces it. |
| [Task-local help link](../techniques/task-local-help-link.md) | Put the relevant support path beside a high-friction step. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Recognize a documented API failure and find the correct recovery action. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
