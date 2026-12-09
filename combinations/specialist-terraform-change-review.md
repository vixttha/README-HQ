<!-- catalog
{
  "title": "Infrastructure change review",
  "summary": "Determine whether a proposed infrastructure change has a documented recovery route.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "terraform",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "separate-stateful-and-replaceable-resource-lifecycles",
    "give-readers-an-upgrade-preflight",
    "preview-changes-before-applying-them",
    "show-a-restore-check-against-a-separate-destination"
  ]
}
-->

# Infrastructure change review

**Reader task.** Determine whether a proposed infrastructure change has a documented recovery route.

**Use when.** A terraform project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Separate stateful and replaceable resource lifecycles](../techniques/separate-stateful-and-replaceable-resource-lifecycles.md) | Explain which components can be replaced independently and where destructive replacement has persistent consequences. |
| [Give readers an upgrade preflight](../techniques/give-readers-an-upgrade-preflight.md) | Link a compatibility check readers can run before an upgrade changes their existing installation. |
| [Preview changes before applying them](../techniques/preview-changes-before-applying-them.md) | When a workflow changes state and offers a preview, give the preview and apply steps distinct labels. |
| [Show a restore check against a separate destination](../techniques/show-a-restore-check-against-a-separate-destination.md) | Pair a backup path with a small restore exercise into a separate destination and show what to inspect in the restored copy. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Determine whether a proposed infrastructure change has a documented recovery route. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
