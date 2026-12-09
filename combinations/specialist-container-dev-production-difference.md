<!-- catalog
{
  "title": "Container development and production targets",
  "summary": "Choose the appropriate image target without treating development tooling as production functionality.",
  "tasks": [
    "overview"
  ],
  "tags": [
    "containers",
    "specialist"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "document-container-build-stage-targets",
    "document-container-runtime-user-and-writable-paths",
    "distinguish-source-from-the-shipped-product",
    "concise-comparison-table"
  ]
}
-->

# Container development and production targets

**Reader task.** Choose the appropriate image target without treating development tooling as production functionality.

**Use when.** A containers project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Document container build stage targets](../techniques/document-container-build-stage-targets.md) | Explain which target is for development, test or runtime and which artifact each emits. |
| [Document container runtime user and writable paths](../techniques/document-container-runtime-user-and-writable-paths.md) | State the expected runtime identity and locations needing write access; link the actual image configuration. |
| [Distinguish source from the shipped product](../techniques/distinguish-source-from-the-shipped-product.md) | Explain what readers are browsing, which product or distribution it produces, and where each set of terms applies. |
| [Concise comparison table](../techniques/concise-comparison-table.md) | Present repeated choices in a table when readers need to compare the same attributes. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Choose the appropriate image target without treating development tooling as production functionality. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
