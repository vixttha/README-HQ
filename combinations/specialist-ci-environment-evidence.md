<!-- catalog
{
  "title": "Environment-specific deployment evidence",
  "summary": "Locate evidence for the actual deployment target and revision.",
  "tasks": [
    "verification"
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
    "document-ci-artifact-retention-window",
    "publication-path-verification",
    "permanent-proof-links"
  ]
}
-->

# Environment-specific deployment evidence

**Reader task.** Locate evidence for the actual deployment target and revision.

**Use when.** A ci project has the documented capabilities or reader needs.

| Ordered technique | Contribution |
| --- | --- |
| [Map deployment environments to targets](../techniques/map-deployment-environments-to-targets.md) | Explain actual environment names, target destinations and environment-specific restrictions without exposing secrets. |
| [Document CI artifact retention window](../techniques/document-ci-artifact-retention-window.md) | State when transient workflow artifacts may expire and where durable evidence is available if retained. |
| [Publication-path verification](../techniques/publication-path-verification.md) | Test links and assets from the path where the README will actually ship. |
| [Permanent proof links](../techniques/permanent-proof-links.md) | Keep verification traceable with a commit-pinned receipt and recorded run, attempt, artifact ID, and digest. |

**Sequence rationale.** Establish the target-specific condition first, then document the necessary route and recognizable outcome or evidence. Adapt or omit steps that do not apply.

**Result to check.** Locate evidence for the actual deployment target and revision. Test the actual target revision; do not treat this proposed composition as proof of a working product.

**Evidence.** Proposed composition; source leads and individual checks are in the linked technique records.
