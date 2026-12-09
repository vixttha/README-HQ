<!-- catalog
{
  "title": "Terraform state boundary",
  "summary": "Inspect planned changes without exposing or accidentally replacing persistent state.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "terraform",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "explain-infrastructure-state-exposure",
    "separate-stateful-and-replaceable-resource-lifecycles",
    "safe-configuration-example",
    "preview-changes-before-applying-them"
  ]
}
-->

# Terraform state boundary

**Reader task.** Inspect planned changes without exposing or accidentally replacing persistent state.

**Use when.** A terraform project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Explain infrastructure state exposure](../techniques/explain-infrastructure-state-exposure.md) | Explain that display masking is not proof of encrypted or secret-free state; describe the supported storage and access route. |
| [Separate stateful and replaceable resource lifecycles](../techniques/separate-stateful-and-replaceable-resource-lifecycles.md) | Explain which components can be replaced independently and where destructive replacement has persistent consequences. |
| [Safe configuration example](../techniques/safe-configuration-example.md) | Use labeled placeholders and explain where values belong. |
| [Preview changes before applying them](../techniques/preview-changes-before-applying-them.md) | When a workflow changes state and offers a preview, give the preview and apply steps distinct labels. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Inspect planned changes without exposing or accidentally replacing persistent state. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
