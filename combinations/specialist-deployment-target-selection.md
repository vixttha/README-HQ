<!-- catalog
{
  "title": "Deployment target selection",
  "summary": "Identify the actual deployment destination and its access requirements.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "ci",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "map-deployment-environments-to-targets",
    "show-the-permissions-automation-needs",
    "safe-configuration-example",
    "scope-boundaries"
  ]
}
-->

# Deployment target selection

**Reader task.** Identify the actual deployment destination and its access requirements.

**Use when.** A ci project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Map deployment environments to targets](../techniques/map-deployment-environments-to-targets.md) | Explain actual environment names, target destinations and environment-specific restrictions without exposing secrets. |
| [Show the permissions automation needs](../techniques/show-the-permissions-automation-needs.md) | Name the caller permissions the example needs and what each one allows. |
| [Safe configuration example](../techniques/safe-configuration-example.md) | Use labeled placeholders and explain where values belong. |
| [Scope boundaries](../techniques/scope-boundaries.md) | Call out material limitations or environments outside the supported scope. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Identify the actual deployment destination and its access requirements. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
