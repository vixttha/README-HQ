<!-- catalog
{
  "title": "API environment routing",
  "summary": "Send the first request to the intended environment and identify its result.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "api",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "show-api-server-selection-rules",
    "give-service-examples-a-sandbox-route",
    "prerequisites-next-to-the-task",
    "expected-output-contract"
  ]
}
-->

# API environment routing

**Reader task.** Send the first request to the intended environment and identify its result.

**Use when.** A api project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Show API server selection rules](../techniques/show-api-server-selection-rules.md) | Label environment and operation-specific base URLs; explain when a server variable changes the endpoint. |
| [Give service examples a sandbox route](../techniques/give-service-examples-a-sandbox-route.md) | Name the sandbox or mock used by the example and state what effects it simulates. |
| [Prerequisites next to the task](../techniques/prerequisites-next-to-the-task.md) | Name tools, versions, access, and prior setup before any commands depend on them. |
| [Expected output contract](../techniques/expected-output-contract.md) | Separate stable result fields from variable example values when exact comparison matters. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Send the first request to the intended environment and identify its result. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
