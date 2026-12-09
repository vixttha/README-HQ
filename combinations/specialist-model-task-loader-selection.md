<!-- catalog
{
  "title": "Model task and loader selection",
  "summary": "Choose a matching model variant, task and loader.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "ai-ml",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "document-model-pipeline-task-metadata",
    "document-model-library-integration-metadata",
    "match-model-variants-to-files-and-runtime",
    "minimal-working-example"
  ]
}
-->

# Model task and loader selection

**Reader task.** Choose a matching model variant, task and loader.

**Use when.** A ai-ml project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Document model pipeline task metadata](../techniques/document-model-pipeline-task-metadata.md) | Use the correct task identifier and connect it to the actual first inference example. |
| [Document model library integration metadata](../techniques/document-model-library-integration-metadata.md) | State the supported library and loading method alongside a matching example; distinguish metadata discovery from execution evidence. |
| [Match model variants to their files and runtime](../techniques/match-model-variants-to-files-and-runtime.md) | List model variant, exact file, precision, base lineage and compatible runtime in one table. |
| [Minimal working example](../techniques/minimal-working-example.md) | Show the smallest realistic input and operation that demonstrate the capability. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Choose a matching model variant, task and loader. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
