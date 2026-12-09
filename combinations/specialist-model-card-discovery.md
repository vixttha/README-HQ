<!-- catalog
{
  "title": "Model card discovery",
  "summary": "Find the intended model task and loading route from consistent metadata.",
  "tasks": [
    "overview"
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
    "expose-discovery-metadata-through-the-readme",
    "capabilities-at-a-glance"
  ]
}
-->

# Model card discovery

**Reader task.** Find the intended model task and loading route from consistent metadata.

**Use when.** A ai-ml project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Document model pipeline task metadata](../techniques/document-model-pipeline-task-metadata.md) | Use the correct task identifier and connect it to the actual first inference example. |
| [Document model library integration metadata](../techniques/document-model-library-integration-metadata.md) | State the supported library and loading method alongside a matching example; distinguish metadata discovery from execution evidence. |
| [Expose discovery metadata through the README](../techniques/expose-discovery-metadata-through-the-readme.md) | Use host-supported metadata for fields such as dataset language, license, tags, and file layout. |
| [Capabilities at a glance](../techniques/capabilities-at-a-glance.md) | Show the few important things readers can do today. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Find the intended model task and loading route from consistent metadata. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
