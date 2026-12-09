<!-- catalog
{
  "title": "API authentication onboarding",
  "summary": "Select a valid credential combination and complete a minimal authorized request.",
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
    "operation-authentication-matrix",
    "explain-alternative-authentication-requirements",
    "safe-configuration-example",
    "minimal-working-example"
  ]
}
-->

# API authentication onboarding

**Reader task.** Select a valid credential combination and complete a minimal authorized request.

**Use when.** A api project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Map authentication requirements per operation](../techniques/operation-authentication-matrix.md) | Group operations by supported authentication method and necessary scope; link the actual contract. |
| [Explain alternative authentication requirements](../techniques/explain-alternative-authentication-requirements.md) | Separate either-or credential choices from requirements that must be satisfied together. |
| [Safe configuration example](../techniques/safe-configuration-example.md) | Use labeled placeholders and explain where values belong. |
| [Minimal working example](../techniques/minimal-working-example.md) | Show the smallest realistic input and operation that demonstrate the capability. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Select a valid credential combination and complete a minimal authorized request. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
